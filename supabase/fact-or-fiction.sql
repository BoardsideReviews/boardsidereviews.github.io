-- Boardside Reviews · Fact or Fiction (daily 3 rounds: two truths, one fiction) leaderboard guard
-- Paste this whole file into Supabase → SQL Editor → New query → Run.
-- Safe to run more than once. The board works without it; this makes it fair.
--
-- How the board works:
--  • One board per day. variant = the California date, e.g. '2026-12-06'.
--  • score = correct × 1000 + (999 − seconds), total = 3999. So more correct answers always
--    win, and among equal scores the faster time ranks higher. Shown as e.g. "3/3 · 1:12".
--  • Each player gets ONE post per day (their first game), so replaying can't improve it.
--  • Only today's board (or yesterday's, for games that end just past midnight) can be posted to.
--  • Three rounds in under 15 seconds isn't humanly possible to read, so those posts are rejected.

create or replace function public.fact_or_fiction_check()
returns trigger language plpgsql security definer set search_path = public as $$
declare
  d date;
  today date := (now() at time zone 'America/Los_Angeles')::date;
begin
  if new.game <> 'fact-or-fiction' then return new; end if;
  begin
    d := to_date(new.variant, 'YYYY-MM-DD');
  exception when others then
    raise exception 'stale_puzzle';
  end;
  if new.variant !~ '^\d{4}-\d{2}-\d{2}$' or d > today or d < today - 1 then
    raise exception 'stale_puzzle';
  end if;
  if new.total <> 3999 or new.score < 0 or new.score > 3999 then raise exception 'bad_time'; end if;
  if (999 - (new.score % 1000)) < 15 then raise exception 'too_quick'; end if;
  if exists (select 1 from public.scores
             where user_id = new.user_id and game = 'fact-or-fiction' and variant = new.variant) then
    raise exception 'fof_once';
  end if;
  return new;
end;
$$;

drop trigger if exists fact_or_fiction_check on public.scores;
create trigger fact_or_fiction_check
  before insert on public.scores
  for each row execute function public.fact_or_fiction_check();

-- Backstop so two posts sent at the same instant can't both land.
create unique index if not exists scores_fof_once
  on public.scores (user_id, variant) where game = 'fact-or-fiction';
