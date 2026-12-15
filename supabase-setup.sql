-- Run in Supabase SQL Editor after creating and confirming your commissioner account.
create table if not exists public.cfdn_commissioners (user_id uuid primary key references auth.users(id) on delete cascade);
alter table public.cfdn_commissioners enable row level security;
revoke all on public.cfdn_commissioners from anon, authenticated;
grant select on public.cfdn_commissioners to authenticated;
drop policy if exists own_role on public.cfdn_commissioners;
create policy own_role on public.cfdn_commissioners for select to authenticated using (user_id = auth.uid());
insert into public.cfdn_commissioners(user_id) select id from auth.users where lower(email)='jjakchristian@gmail.com' and email_confirmed_at is not null on conflict do nothing;
create table if not exists public.cfdn_official (id text primary key, data jsonb not null);
alter table public.cfdn_official enable row level security;
grant select on public.cfdn_official to anon, authenticated;
grant insert, update, delete on public.cfdn_official to authenticated;
drop policy if exists public_read on public.cfdn_official;
create policy public_read on public.cfdn_official for select using (true);
drop policy if exists commissioner_write on public.cfdn_official;
create policy commissioner_write on public.cfdn_official for all to authenticated using (exists(select 1 from public.cfdn_commissioners where user_id=auth.uid())) with check (exists(select 1 from public.cfdn_commissioners where user_id=auth.uid()));
select user_id from public.cfdn_commissioners;