create or replace 
    function eval(expression text) 
    returns integer
    as $body$
declare
  result integer;
begin
  execute 'SELECT ' || expression 
  into result;
  return result;
end;
$body$
language plpgsql;
SELECT eval('2*2');