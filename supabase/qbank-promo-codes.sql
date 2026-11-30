-- Boardside Reviews · promo codes and class groups
-- Paste this whole file into Supabase → SQL Editor → New query → Run.
-- Safe to run more than once. If anything doesn't match what's expected, it stops
-- with a message and changes nothing.
--
-- Two kinds of code
--   • FREE (free trials): full question bank access for everyone who uses it, until the code's end date
--     (the end of that day, Pacific time). Works the moment it's entered.
--   • PAID: works like the regular plans. A code offers 6 months, 12 months, or both, each with its own
--     price (e.g. a founders code: $119.99 for 6 months or $159.99 for 12). Each buyer picks a length
--     and gets it from the moment they pay. Entering the code shows the price(s); they get in once
--     they've paid (checkout opens at launch, when Stripe is connected; it calls qb_promo_grant_paid
--     for each payment). The limit counts all buyers together, whichever length they pick.
--     Resets match the plans: 6 months none, 12 months one.
--     Free-trial members get one reset.
--   • Either kind can have a limit on how many people may use it. Once it's full, after a free code's
--     end date, or while you've paused it, no one new can use it.
--   • Everyone who used the same code is one group. Every member (not just chiefs) sees the group's
--     class average by subject next to their own score, if the code has class averages on.
--     Averages are anonymous and only appear once at least 3 members have answered in that subject.
--   • You can ban one person from a code: they lose that code's access and leave its averages.
--     Their seat frees up.
--   • Regular purchased access (qb_access) is separate and is never changed by a code.
--
-- Group sessions: anyone with full question bank access (a plan or a code) can now host full
-- question bank sessions. The old "Group session hosts" list on the admin page is gone.

-- ─────────────────────────────────────────────────────────────
-- 0. SAFETY CHECK: the three question bank functions this file updates must be the versions
--    it was written for (or already updated by this file). Otherwise stop, change nothing.
-- ─────────────────────────────────────────────────────────────
do $chk$
declare
  n text; body text; ok boolean;
  norm text;
begin
  -- qb_has_access
  select regexp_replace(prosrc, '\s+', ' ', 'g') into body from pg_proc
   where proname = 'qb_has_access' and pronamespace = 'public'::regnamespace;
  body := btrim(coalesce(body, ''));
  ok := body in (
    'select auth.uid() is not null and exists ( select 1 from public.qb_access a where a.email = public.qb_email() and (a.expires_at is null or a.expires_at > now()) );')
    or body like '%qb_promo_has_access%';
  if not ok then raise exception 'STOPPED, nothing changed. qb_has_access is different from expected. Send Claude this: %', body; end if;

  -- qb_me
  select regexp_replace(prosrc, '\s+', ' ', 'g') into body from pg_proc
   where proname = 'qb_me' and pronamespace = 'public'::regnamespace;
  body := btrim(coalesce(body, ''));
  ok := body in (
    'select json_build_object( ''email'', public.qb_email(), ''access'', public.qb_has_access(), ''unlimited'', coalesce(a.unlimited_resets, false), ''resets_left'', case when a.unlimited_resets then null else greatest(0, 1 - coalesce(a.resets_used, 0)) end ) from (select 1) one left join public.qb_access a on a.email = public.qb_email();')
    or body like '%qb_promo_redemptions%';
  if not ok then raise exception 'STOPPED, nothing changed. qb_me is different from expected. Send Claude this: %', body; end if;

  -- qb_reset
  select regexp_replace(prosrc, '\s+', ' ', 'g') into body from pg_proc
   where proname = 'qb_reset' and pronamespace = 'public'::regnamespace;
  body := btrim(coalesce(body, ''));
  ok := body in (
    'declare uid uuid := public.qb_require(); a public.qb_access; begin select * into a from public.qb_access where email = public.qb_email() for update; if not a.unlimited_resets and a.resets_used >= 1 then raise exception ''no_resets_left''; end if; delete from public.qb_blocks where user_id = uid; delete from public.qb_status where user_id = uid; update public.qb_access set resets_used = resets_used + 1 where email = a.email; return public.qb_me(); end;')
    or body like '%qb_promo_redemptions%';
  if not ok then raise exception 'STOPPED, nothing changed. qb_reset is different from expected. Send Claude this: %', body; end if;
end
$chk$;


-- ─────────────────────────────────────────────────────────────
-- 1. TABLES
-- ─────────────────────────────────────────────────────────────
create table if not exists public.qb_promo_codes (
  code        text primary key check (code ~ '^[A-Z0-9-]{3,30}$'),   -- stored in capitals
  name        text not null,                 -- group name members see, e.g. 'Baylor IM PGY-3'
  note        text,                          -- private note, only on the admin page
  max_uses    integer check (max_uses is null or max_uses >= 1),   -- null = no limit
  ends_on     date,                          -- FREE codes: access ends after this day (Pacific time)
  open        boolean not null default true, -- false = paused: no new sign-ups
  averages    boolean not null default true, -- members see class averages
  created_at  timestamptz not null default now()
);
alter table public.qb_promo_codes add column if not exists price_cents integer not null default 0;   -- 0 = free
alter table public.qb_promo_codes add column if not exists months integer;                          -- (older single-length field)
alter table public.qb_promo_codes add column if not exists price6_cents integer;    -- PAID: 6-month price (null = not offered)
alter table public.qb_promo_codes add column if not exists price12_cents integer;   -- PAID: 12-month price (null = not offered)
-- codes made with the older single price + length move to the two-price fields
update public.qb_promo_codes set price6_cents = case when months = 6 then price_cents end,
                                 price12_cents = case when months = 12 then price_cents end
 where price_cents > 0 and months is not null and price6_cents is null and price12_cents is null;
alter table public.qb_promo_codes alter column ends_on drop not null;

create table if not exists public.qb_promo_redemptions (
  code        text not null references public.qb_promo_codes(code) on update cascade on delete cascade,
  user_id     uuid not null references auth.users(id) on delete cascade,
  email       text not null,
  redeemed_at timestamptz not null default now(),
  banned      boolean not null default false,
  banned_at   timestamptz,
  resets_used integer not null default 0,
  primary key (code, user_id)
);
alter table public.qb_promo_redemptions add column if not exists paid_cents integer;         -- what they paid
alter table public.qb_promo_redemptions add column if not exists access_until timestamptz;  -- PAID: purchase + 6/12 months
alter table public.qb_promo_redemptions add column if not exists months integer;             -- PAID: the length they bought
update public.qb_promo_redemptions r set months = c.months from public.qb_promo_codes c
 where c.code = r.code and r.months is null and r.access_until is not null and c.months is not null;
create index if not exists qb_promo_redemptions_user on public.qb_promo_redemptions (user_id);

-- wrong codes typed, to slow down guessing (kept 1 day)
create table if not exists public.qb_promo_tries (
  user_id uuid not null,
  at      timestamptz not null default now()
);
create index if not exists qb_promo_tries_user on public.qb_promo_tries (user_id, at);

alter table public.qb_promo_codes       enable row level security;
alter table public.qb_promo_redemptions enable row level security;
alter table public.qb_promo_tries       enable row level security;
revoke all on public.qb_promo_codes, public.qb_promo_redemptions, public.qb_promo_tries from anon, authenticated;

-- ─────────────────────────────────────────────────────────────
-- 2. HELPERS (not callable from the website)
-- ─────────────────────────────────────────────────────────────
-- the moment a free code's access ends: midnight Pacific at the end of ends_on
create or replace function public.qb_promo_end(d date)
returns timestamptz language sql immutable set search_path = public as $$
  select ((d + 1)::timestamp at time zone 'America/Los_Angeles');
$$;

-- when one member's access from a code ends: paid = their own 6/12 months; free = the code's end date
create or replace function public.qb_promo_member_end(p_access_until timestamptz, p_ends_on date)
returns timestamptz language sql immutable set search_path = public as $$
  select coalesce(p_access_until, case when p_ends_on is not null then public.qb_promo_end(p_ends_on) end);
$$;

-- the same moment as a calendar day (for showing "until March 31, 2027")
create or replace function public.qb_promo_member_day(p_access_until timestamptz, p_ends_on date)
returns date language sql immutable set search_path = public as $$
  select coalesce(p_ends_on, (p_access_until at time zone 'America/Los_Angeles')::date);
$$;

-- does this person have access through a code right now?
create or replace function public.qb_promo_has_access(p_user uuid)
returns boolean language sql stable security definer set search_path = public as $$
  select p_user is not null and exists (
    select 1 from public.qb_promo_redemptions r join public.qb_promo_codes c on c.code = r.code
    where r.user_id = p_user and not r.banned
      and now() < public.qb_promo_member_end(r.access_until, case when r.access_until is null then c.ends_on end));
$$;

-- resets a code-only learner may use: 6-month purchases none, 12-month purchases and free trials one
create or replace function public.qb_promo_resets_left(p_user uuid)
returns integer language sql stable security definer set search_path = public as $$
  select greatest(0, coalesce(max(case when r.months = 6 then 0 else 1 end), 0) - coalesce(max(r.resets_used), 0))::int
  from public.qb_promo_redemptions r join public.qb_promo_codes c on c.code = r.code
  where r.user_id = p_user and not r.banned
    and now() < public.qb_promo_member_end(r.access_until, case when r.access_until is null then c.ends_on end);
$$;
revoke execute on function public.qb_promo_end(date), public.qb_promo_member_end(timestamptz, date),
  public.qb_promo_member_day(timestamptz, date), public.qb_promo_has_access(uuid), public.qb_promo_resets_left(uuid)
  from public, anon, authenticated;

-- ─────────────────────────────────────────────────────────────
-- 3. ACCESS: a plan OR an active code
-- ─────────────────────────────────────────────────────────────
create or replace function public.qb_has_access()
returns boolean language sql stable security definer set search_path = public as $$
  select auth.uid() is not null and (
    exists (
      select 1 from public.qb_access a
      where a.email = public.qb_email() and (a.expires_at is null or a.expires_at > now()))
    or public.qb_promo_has_access(auth.uid()));
$$;

-- people with access only through a code: resets come from their code (see qb_promo_resets_left)
create or replace function public.qb_me()
returns json language sql stable security definer set search_path = public as $$
  select json_build_object(
    'email', public.qb_email(),
    'access', public.qb_has_access(),
    'unlimited', coalesce(a.unlimited_resets, false),
    'resets_left', case when a.unlimited_resets then null
                        when a.email is not null then greatest(0, 1 - coalesce(a.resets_used, 0))
                        else public.qb_promo_resets_left(auth.uid()) end   -- uses qb_promo_redemptions
  )
  from (select 1) one
  left join public.qb_access a on a.email = public.qb_email();
$$;

create or replace function public.qb_reset()
returns json language plpgsql security definer set search_path = public as $$
declare
  uid uuid := public.qb_require();
  a public.qb_access;
begin
  select * into a from public.qb_access where email = public.qb_email() for update;
  if found then
    if not a.unlimited_resets and a.resets_used >= 1 then raise exception 'no_resets_left'; end if;
  elsif public.qb_promo_resets_left(uid) < 1 then    -- access only through qb_promo_redemptions
    raise exception 'no_resets_left';
  end if;
  delete from public.qb_blocks where user_id = uid;
  delete from public.qb_status where user_id = uid;
  if a.email is not null then
    update public.qb_access set resets_used = resets_used + 1 where email = a.email;
  else
    update public.qb_promo_redemptions set resets_used = resets_used + 1 where user_id = uid;
  end if;
  return public.qb_me();
end;
$$;

-- group sessions: anyone with full access can host full question bank sessions
-- (boardsidereviews@gmail.com stays a host through the old host list)
create or replace function public.qb_gs_can_host_bank()
returns boolean language sql stable security definer set search_path = public, auth as $$
  select public.qb_has_access()
      or exists (select 1 from auth.users u join public.qb_room_hosts h on lower(h.email) = lower(u.email)
                 where u.id = auth.uid() and u.email_confirmed_at is not null);
$$;
revoke execute on function public.qb_gs_can_host_bank() from public, anon, authenticated;

-- ─────────────────────────────────────────────────────────────
-- 4. FOR THE WEBSITE (signed-in learners)
-- ─────────────────────────────────────────────────────────────
-- use a code. Returns {ok:true, ...} or {ok:false, error:'bad_code'|'closed'|'expired'|'full'|'banned'|
-- 'slow_down'|'not_verified'|'needs_payment'}. A paid code returns needs_payment with its price and months.
create or replace function public.qb_promo_redeem(p_code text)
returns json language plpgsql volatile security definer set search_path = public, auth as $$
declare
  uid uuid := auth.uid();
  k text := upper(regexp_replace(coalesce(p_code, ''), '\s', '', 'g'));
  c public.qb_promo_codes;
  r public.qb_promo_redemptions;
  used integer;
  em text;
begin
  if uid is null then raise exception 'not_signed_in'; end if;
  if not public.qb_email_verified() then return json_build_object('ok', false, 'error', 'not_verified'); end if;
  delete from public.qb_promo_tries where at < now() - interval '1 day';
  if (select count(*) from public.qb_promo_tries where user_id = uid and at > now() - interval '1 hour') >= 10 then
    return json_build_object('ok', false, 'error', 'slow_down');
  end if;
  select * into c from public.qb_promo_codes where code = k for update;
  if not found then
    insert into public.qb_promo_tries (user_id) values (uid);
    return json_build_object('ok', false, 'error', 'bad_code');
  end if;
  select * into r from public.qb_promo_redemptions where code = k and user_id = uid;
  if found and r.banned then return json_build_object('ok', false, 'error', 'banned'); end if;
  if found and now() < public.qb_promo_member_end(r.access_until, case when r.access_until is null then c.ends_on end) then
    return json_build_object('ok', true, 'already', true, 'code', c.code, 'name', c.name,
                             'ends_on', public.qb_promo_member_day(r.access_until, case when r.access_until is null then c.ends_on end));
  end if;
  if c.price_cents = 0 and now() >= public.qb_promo_end(c.ends_on) then return json_build_object('ok', false, 'error', 'expired'); end if;
  if not c.open then return json_build_object('ok', false, 'error', 'closed'); end if;
  select count(*) into used from public.qb_promo_redemptions where code = k and not banned and user_id <> uid;
  if c.max_uses is not null and used >= c.max_uses then return json_build_object('ok', false, 'error', 'full'); end if;
  if c.price_cents > 0 then                         -- paid code: checkout first (qb_promo_grant_paid adds them)
    return json_build_object('ok', false, 'error', 'needs_payment', 'code', c.code, 'name', c.name,
                             'price6_cents', c.price6_cents, 'price12_cents', c.price12_cents);
  end if;
  select lower(u.email) into em from auth.users u where u.id = uid;
  insert into public.qb_promo_redemptions (code, user_id, email) values (k, uid, coalesce(em, public.qb_email()))
  on conflict (code, user_id) do nothing;
  return json_build_object('ok', true, 'already', false, 'code', c.code, 'name', c.name, 'ends_on', c.ends_on);
end;
$$;

-- after a successful payment for a paid code: add the buyer for the length they picked (6 or 12 months)
-- from now (a repeat purchase extends from where their current access ends). Called by the checkout
-- webhook, never the website.
drop function if exists public.qb_promo_grant_paid(text, uuid, integer);
create or replace function public.qb_promo_grant_paid(p_code text, p_user uuid, p_paid_cents integer, p_months integer)
returns json language plpgsql volatile security definer set search_path = public, auth as $$
declare k text := upper(coalesce(p_code, '')); c public.qb_promo_codes; em text; until timestamptz;
begin
  select * into c from public.qb_promo_codes where code = k for update;
  if not found then raise exception 'bad_code'; end if;
  if c.price_cents = 0 then raise exception 'not_paid_code'; end if;
  if not ((p_months = 6 and coalesce(c.price6_cents, 0) > 0) or (p_months = 12 and coalesce(c.price12_cents, 0) > 0)) then raise exception 'length_not_offered'; end if;
  select lower(u.email) into em from auth.users u where u.id = p_user;
  if em is null then raise exception 'no_user'; end if;
  insert into public.qb_promo_redemptions as r (code, user_id, email, paid_cents, access_until, months)
  values (k, p_user, em, p_paid_cents, now() + make_interval(months => p_months), p_months)
  on conflict (code, user_id) do update
    set paid_cents = coalesce(r.paid_cents, 0) + excluded.paid_cents, banned = false, banned_at = null,
        months = greatest(coalesce(r.months, 0), p_months),
        access_until = greatest(coalesce(r.access_until, now()), now()) + make_interval(months => p_months)
  returning access_until into until;
  return json_build_object('ok', true, 'code', c.code, 'name', c.name, 'access_until', until);
end;
$$;
revoke execute on function public.qb_promo_grant_paid(text, uuid, integer, integer) from public, anon, authenticated;

-- the caller's code groups, with class averages where the code has them on.
-- Each member's % correct (last answer to each question) is averaged, so heavy users don't outweigh
-- the rest. A class average (overall or per subject) shows only when at least 3 members have answered.
create or replace function public.qb_my_groups()
returns json language plpgsql stable security definer set search_path = public as $$
declare uid uuid := auth.uid();
begin
  if uid is null then return '[]'::json; end if;
  return (
    select coalesce(json_agg(json_build_object(
             'code', c.code, 'name', c.name,
             'ends_on', public.qb_promo_member_day(me.access_until, case when me.access_until is null then c.ends_on end),
             'averages', c.averages,
             'members', (select count(*) from public.qb_promo_redemptions x where x.code = c.code and not x.banned),
             'overall', case when c.averages then ov.j end,
             'subjects', case when c.averages then sj.j end)
           order by me.redeemed_at desc), '[]'::json)
    from public.qb_promo_redemptions me
    join public.qb_promo_codes c on c.code = me.code
    cross join lateral (
      select coalesce(json_agg(json_build_object(
               'subject', t.subject, 'members_answered', t.m,
               'class_pct', case when t.m >= 3 then t.cp end,
               'my_pct', t.mp, 'my_used', t.mu)
             order by (t.m >= 3) desc, t.cp, t.subject), '[]'::json) as j
      from (
        select p.subject, count(*) as m,
               round(avg(100.0 * p.k / p.n))::int as cp,
               max(round(100.0 * p.k / p.n)::int) filter (where p.user_id = uid) as mp,
               max(p.n) filter (where p.user_id = uid) as mu
        from (
          select st.user_id, q.subject, count(*) as n, count(*) filter (where st.last_correct) as k
          from public.qb_promo_redemptions m
          join public.qb_status st on st.user_id = m.user_id
          join public.qb_questions q on q.id = st.question_id and q.active
          where m.code = c.code and not m.banned
          group by st.user_id, q.subject) p
        group by p.subject) t
    ) sj
    cross join lateral (
      select json_build_object(
               'members_answered', count(*),
               'class_pct', case when count(*) >= 3 then round(avg(100.0 * o.k / o.n))::int end,
               'my_pct', max(round(100.0 * o.k / o.n)::int) filter (where o.user_id = uid)) as j
      from (
        select st.user_id, count(*) as n, count(*) filter (where st.last_correct) as k
        from public.qb_promo_redemptions m
        join public.qb_status st on st.user_id = m.user_id
        join public.qb_questions q on q.id = st.question_id and q.active
        where m.code = c.code and not m.banned
        group by st.user_id) o
    ) ov
    where me.user_id = uid and not me.banned
      and now() < public.qb_promo_member_end(me.access_until, case when me.access_until is null then c.ends_on end));
end;
$$;

revoke execute on function public.qb_promo_redeem(text), public.qb_my_groups() from public, anon;
grant execute on function public.qb_promo_redeem(text), public.qb_my_groups() to authenticated;

-- ─────────────────────────────────────────────────────────────
-- 5. ADMIN PAGE
-- ─────────────────────────────────────────────────────────────
create or replace function public.admin_promo_codes()
returns json language plpgsql stable security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  return (select coalesce(json_agg(json_build_object(
            'code', c.code, 'name', c.name, 'note', c.note, 'max_uses', c.max_uses,
            'price_cents', c.price_cents, 'price6_cents', c.price6_cents, 'price12_cents', c.price12_cents, 'ends_on', c.ends_on,
            'used6', (select count(*) from public.qb_promo_redemptions r where r.code = c.code and not r.banned and r.months = 6),
            'used12', (select count(*) from public.qb_promo_redemptions r where r.code = c.code and not r.banned and r.months = 12),
            'ended', c.price_cents = 0 and c.ends_on is not null and now() >= public.qb_promo_end(c.ends_on),
            'open', c.open, 'averages', c.averages, 'created_at', c.created_at,
            'used', (select count(*) from public.qb_promo_redemptions r where r.code = c.code and not r.banned),
            'banned', (select count(*) from public.qb_promo_redemptions r where r.code = c.code and r.banned),
            'last_used', (select max(r.redeemed_at) from public.qb_promo_redemptions r where r.code = c.code))
          order by (c.price_cents = 0 and c.ends_on is not null and now() >= public.qb_promo_end(c.ends_on)), c.created_at desc), '[]'::json)
          from public.qb_promo_codes c);
end;
$$;

-- create (p_new = true) or edit a code.
--   free trial: no prices; p_ends_on required
--   paid:       a 6-month price, a 12-month price, or both (null = that length isn't offered); p_ends_on ignored
-- A code can't switch between free and paid once someone has used it.
drop function if exists public.admin_promo_save(text, text, text, integer, date, boolean, boolean, boolean);
drop function if exists public.admin_promo_save(text, text, text, integer, date, boolean, boolean, boolean, integer);
drop function if exists public.admin_promo_save(text, text, text, integer, date, boolean, boolean, boolean, integer, integer);
create or replace function public.admin_promo_save(p_code text, p_name text, p_note text, p_max integer,
                                                    p_ends_on date, p_open boolean, p_averages boolean, p_new boolean,
                                                    p_price6_cents integer, p_price12_cents integer)
returns json language plpgsql volatile security definer set search_path = public as $$
declare
  k text := upper(regexp_replace(coalesce(p_code, ''), '\s', '', 'g'));
  p6 integer := nullif(coalesce(p_price6_cents, 0), 0);
  p12 integer := nullif(coalesce(p_price12_cents, 0), 0);
  price integer := coalesce(least(p6, p12), 0);     -- 0 = free trial; otherwise the lowest offered price
  old public.qb_promo_codes;
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  if k !~ '^[A-Z0-9-]{3,30}$' then raise exception 'bad_code'; end if;
  if nullif(trim(coalesce(p_name, '')), '') is null then raise exception 'need_name'; end if;
  if p_max is not null and p_max < 1 then raise exception 'bad_max'; end if;
  if coalesce(p6, 1) < 1 or coalesce(p12, 1) < 1 or coalesce(p6, 0) > 1000000 or coalesce(p12, 0) > 1000000 then raise exception 'bad_price'; end if;
  if price = 0 and p_ends_on is null then raise exception 'need_date'; end if;
  if p_new then
    if exists (select 1 from public.qb_promo_codes where code = k) then raise exception 'code_taken'; end if;
    insert into public.qb_promo_codes (code, name, note, max_uses, ends_on, open, averages, price_cents, price6_cents, price12_cents, months)
    values (k, trim(p_name), nullif(trim(coalesce(p_note, '')), ''), p_max,
            case when price = 0 then p_ends_on end, coalesce(p_open, true), coalesce(p_averages, true),
            price, p6, p12, null);
  else
    select * into old from public.qb_promo_codes where code = k for update;
    if not found then raise exception 'no_code'; end if;
    if (old.price_cents > 0) <> (price > 0)
       and exists (select 1 from public.qb_promo_redemptions where code = k) then
      raise exception 'type_locked';
    end if;
    update public.qb_promo_codes set name = trim(p_name), note = nullif(trim(coalesce(p_note, '')), ''),
           max_uses = p_max, open = coalesce(p_open, open), averages = coalesce(p_averages, averages),
           price_cents = price, price6_cents = p6, price12_cents = p12, months = null,
           ends_on = case when price = 0 then p_ends_on end
     where code = k;
  end if;
  return public.admin_promo_codes();
end;
$$;

-- a code can only be deleted while no one has used it (otherwise pause it, or end a free one earlier)
create or replace function public.admin_promo_delete(p_code text)
returns json language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  if exists (select 1 from public.qb_promo_redemptions where code = upper(p_code)) then raise exception 'in_use'; end if;
  delete from public.qb_promo_codes where code = upper(p_code);
  return public.admin_promo_codes();
end;
$$;

-- who used a code (no scores, only how many questions they've done), and until when
create or replace function public.admin_promo_members(p_code text)
returns json language plpgsql stable security definer set search_path = public, auth as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  return (select coalesce(json_agg(json_build_object(
            'user_id', r.user_id, 'email', r.email,
            'name', trim(coalesce(u.raw_user_meta_data ->> 'first_name', '') || ' ' || coalesce(u.raw_user_meta_data ->> 'last_name', '')),
            'redeemed_at', r.redeemed_at, 'banned', r.banned, 'banned_at', r.banned_at,
            'answered', (select count(*) from public.qb_status s where s.user_id = r.user_id),
            'paid_cents', r.paid_cents, 'months', r.months,
            'until', public.qb_promo_member_day(r.access_until, case when r.access_until is null then c.ends_on end),
            'active', now() < coalesce(public.qb_promo_member_end(r.access_until, case when r.access_until is null then c.ends_on end), now()),
            'paid', exists (select 1 from public.qb_access a where a.email = r.email and (a.expires_at is null or a.expires_at > now())))
          order by r.banned, r.redeemed_at desc), '[]'::json)
          from public.qb_promo_redemptions r join public.qb_promo_codes c on c.code = r.code
          left join auth.users u on u.id = r.user_id
          where r.code = upper(p_code));
end;
$$;

create or replace function public.admin_promo_ban(p_code text, p_user uuid, p_ban boolean)
returns json language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  update public.qb_promo_redemptions set banned = coalesce(p_ban, true),
         banned_at = case when coalesce(p_ban, true) then now() end
   where code = upper(p_code) and user_id = p_user;
  return public.admin_promo_members(p_code);
end;
$$;

revoke execute on function public.admin_promo_codes(),
  public.admin_promo_save(text, text, text, integer, date, boolean, boolean, boolean, integer, integer),
  public.admin_promo_delete(text), public.admin_promo_members(text), public.admin_promo_ban(text, uuid, boolean)
  from public, anon;
grant execute on function public.admin_promo_codes(),
  public.admin_promo_save(text, text, text, integer, date, boolean, boolean, boolean, integer, integer),
  public.admin_promo_delete(text), public.admin_promo_members(text), public.admin_promo_ban(text, uuid, boolean)
  to authenticated;

select 'Promo codes are ready' as status, (select count(*) from public.qb_promo_codes) as codes;
