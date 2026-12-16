-- Apply once as project postgres on the seeded HW8 project (Postgres 17).
-- No passwords. Set each login password separately with psql's interactive prompt.
begin;
create extension if not exists vector with schema extensions;
create role fc_hw8_reader login noinherit nosuperuser nocreatedb nocreaterole nobypassrls;
create role fc_hw8_indexer login noinherit nosuperuser nocreatedb nocreaterole nobypassrls;
grant fc_hw8_reader, fc_hw8_indexer to postgres with inherit false, set true;
alter role fc_hw8_reader set default_transaction_read_only = on;

grant usage on schema ferncastle to fc_hw8_reader;
grant select (customer_id, club_member, club_since, delivery_zone)
  on ferncastle.customers to fc_hw8_reader;
grant select on ferncastle.orders, ferncastle.order_items, ferncastle.products to fc_hw8_reader;

alter table ferncastle.customers enable row level security;
alter table ferncastle.orders enable row level security;
alter table ferncastle.order_items enable row level security;
alter table ferncastle.products enable row level security;
create policy fc_customer on ferncastle.customers for select to fc_hw8_reader
  using (customer_id = nullif(current_setting('hw8.customer', true), ''));
create policy fc_orders on ferncastle.orders for select to fc_hw8_reader
  using (customer_id = nullif(current_setting('hw8.customer', true), ''));
create policy fc_lines on ferncastle.order_items for select to fc_hw8_reader
  using (exists (select 1 from ferncastle.orders o
                 where o.order_id = order_items.order_id
                   and o.customer_id = nullif(current_setting('hw8.customer', true), '')));
create policy fc_catalog on ferncastle.products for select to fc_hw8_reader using (true);

create schema fc_policy;
revoke all on schema fc_policy from public, anon, authenticated;
grant usage on schema fc_policy, extensions to fc_hw8_reader, fc_hw8_indexer;
create table fc_policy.chunks (
  document text not null,
  section text not null,
  title text not null,
  pages text not null,
  body text not null,
  embedding extensions.vector(1536) not null,
  primary key (document, section)
);
revoke all on fc_policy.chunks from public, anon, authenticated;
alter table fc_policy.chunks enable row level security;
grant select on fc_policy.chunks to fc_hw8_reader, fc_hw8_indexer;
grant insert on fc_policy.chunks to fc_hw8_indexer;
create policy fc_search on fc_policy.chunks for select to fc_hw8_reader, fc_hw8_indexer using (true);
create policy fc_load on fc_policy.chunks for insert to fc_hw8_indexer with check (true);
commit;
