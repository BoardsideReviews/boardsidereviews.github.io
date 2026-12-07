-- Boardside Reviews · admin lock (Dec 2026)
-- Paste into Supabase → SQL Editor → Run. Safe to run more than once.
--
-- Admin tools now need BOTH the account password and a fresh emailed code, checked here in the database.
-- An unlock lasts 2 hours, is extended while an admin page is in use (12 hours at most), and belongs to one sign-in session.
-- Being signed in to the question bank or the games no longer opens anything in admin.
-- To undo everything: run the three lines at the very bottom.

create table if not exists public.admin_gate (
  user_id uuid primary key references auth.users(id) on delete cascade,
  pw_at   timestamptz not null
);
create table if not exists public.admin_unlocks (
  session_id uuid primary key,
  user_id    uuid not null references auth.users(id) on delete cascade,
  opened_at  timestamptz not null default now(),
  until      timestamptz not null
);
alter table public.admin_gate enable row level security;
alter table public.admin_unlocks enable row level security;
revoke all on public.admin_gate, public.admin_unlocks from anon, authenticated;

-- Is this email on the admin list? (the old check, kept under a new name)
create or replace function public.is_admin_account()
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins a where lower(a.email) = lower(coalesce(auth.jwt() ->> 'email', '')));
$$;

-- When did this session sign in by the given method? (from the signed token, so it can't be faked)
create or replace function public.admin_signed_by(p_methods text[])
returns timestamptz language sql stable security definer set search_path = public as $$
  select max(to_timestamp((m ->> 'timestamp')::double precision))
  from jsonb_array_elements(case when jsonb_typeof(auth.jwt()::jsonb -> 'amr') = 'array' then auth.jwt()::jsonb -> 'amr' else '[]'::jsonb end) m
  where m ->> 'method' = any (p_methods);
$$;

-- Anything that used the old check for a reason other than opening admin tools (for example, protecting the
-- owner account from deletion) keeps the old meaning. Functions with "admin" in the name (admin_..., qb_admin_...) are
-- admin tools and get locked. This runs before is_admin() changes below.
do $$
declare f record;
begin
  for f in
    select p.oid, p.proname from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'public' and p.prokind = 'f' and p.proname not like '%admin%'
      and p.prosrc ~ '\mis_admin\(\)'
  loop
    execute regexp_replace(pg_get_functiondef(f.oid), '\mis_admin\(\)', 'is_admin_account()', 'g');
    raise notice 'kept the email-only check in %', f.proname;
  end loop;
end $$;

-- Every admin_ function calls is_admin(), so this one change locks all of them.
create or replace function public.is_admin()
returns boolean language sql stable security definer set search_path = public as $$
  select public.is_admin_account() and exists (
    select 1 from public.admin_unlocks u
    where u.session_id::text = auth.jwt() ->> 'session_id' and u.user_id = auth.uid() and u.until > now());
$$;

-- Step 1: called right after signing in with the password
create or replace function public.admin_gate_start()
returns boolean language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.is_admin_account() then raise exception 'not_admin'; end if;
  if coalesce(public.admin_signed_by(array['password']), '-infinity') < now() - interval '5 minutes' then raise exception 'password_needed'; end if;
  insert into public.admin_gate (user_id, pw_at) values (auth.uid(), now()) on conflict (user_id) do update set pw_at = now();
  return true;
end $$;

-- Step 2: called right after entering the emailed code (which starts a new session)
create or replace function public.admin_gate_finish()
returns boolean language plpgsql volatile security definer set search_path = public as $$
declare ok boolean;
begin
  if not public.is_admin_account() then raise exception 'not_admin'; end if;
  if coalesce(public.admin_signed_by(array['otp', 'magiclink']), '-infinity') < now() - interval '5 minutes' then raise exception 'code_needed'; end if;
  delete from public.admin_gate where user_id = auth.uid() and pw_at > now() - interval '15 minutes' returning true into ok;
  if ok is null then raise exception 'password_needed'; end if;
  delete from public.admin_unlocks where until < now();
  insert into public.admin_unlocks (session_id, user_id, until) values ((auth.jwt() ->> 'session_id')::uuid, auth.uid(), now() + interval '2 hours')
  on conflict (session_id) do update set opened_at = now(), until = excluded.until;
  return true;
end $$;

create or replace function public.admin_gate_touch()
returns boolean language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.is_admin() then return false; end if;
  update public.admin_unlocks set until = least(now() + interval '2 hours', opened_at + interval '12 hours') where session_id::text = auth.jwt() ->> 'session_id';
  return true;
end $$;

create or replace function public.admin_gate_lock()
returns void language sql volatile security definer set search_path = public as $$
  delete from public.admin_unlocks where user_id = auth.uid();
$$;

-- Personal files: only the owner, not other admins.
alter table public.admin_private_files add column if not exists owner_only boolean not null default true;
create or replace function public.admin_is_owner()
returns boolean language sql stable security definer set search_path = public as $$
  select public.is_admin() and lower(coalesce(auth.jwt() ->> 'email', '')) = 'boardsidereviews@gmail.com';
$$;
create or replace function public.admin_get_private_file(p_name text)
returns text language plpgsql stable security definer set search_path = public as $$
declare v text;
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  select body into v from public.admin_private_files where name = p_name and (not owner_only or public.admin_is_owner());
  return v;
end $$;
create or replace function public.admin_private_file_info(p_name text)
returns table (bytes int, updated_at timestamptz) language plpgsql stable security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  return query select octet_length(f.body), f.updated_at from public.admin_private_files f where f.name = p_name and (not f.owner_only or public.admin_is_owner());
end $$;
create or replace function public.admin_set_private_file(p_name text, p_body text)
returns void language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.admin_is_owner() then raise exception 'not_admin'; end if;
  if p_name !~ '^[a-z0-9-]{1,40}$' then raise exception 'bad_name'; end if;
  if p_body is null or octet_length(p_body) > 5000000 then raise exception 'too_big'; end if;
  insert into public.admin_private_files (name, body, updated_at) values (p_name, p_body, now())
  on conflict (name) do update set body = excluded.body, updated_at = now();
end $$;

revoke all on function public.is_admin_account(), public.admin_signed_by(text[]), public.admin_is_owner(), public.admin_gate_start(), public.admin_gate_finish(), public.admin_gate_touch(), public.admin_gate_lock() from public, anon;
grant execute on function public.is_admin_account(), public.admin_gate_start(), public.admin_gate_finish(), public.admin_gate_touch(), public.admin_gate_lock(), public.admin_is_owner() to authenticated;

select (select count(*) from public.admins) as admins, (select count(*) from public.admin_private_files) as private_files;

-- UNDO (puts the old email-only check back):
-- create or replace function public.is_admin() returns boolean language sql stable security definer set search_path = public as $$
--   select exists (select 1 from public.admins a where lower(a.email) = lower(coalesce(auth.jwt() ->> 'email', ''))); $$;
