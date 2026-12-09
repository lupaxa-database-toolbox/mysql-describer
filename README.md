<p align="center">
  <a href="https://github.com/lupaxa-database-toolbox">
    <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/organisations/database-toolbox/readme-logo.png" alt="Database Toolbox" />
  </a>
</p>

<h1 align="center">MySQL Describer</h1>

MySQL Describer prints the column layout of tables in a MySQL or MariaDB database. Each table is a text table of field, type, nullability, key, default, and extra. Inline MySQL type comments are stripped from the type string.

The PyPI name is `lupaxa-mysql-describer`. The import path is `lupaxa.mysql_describer`. The console script is `mysql-describer`.

## Install

```bash
pip install lupaxa-mysql-describer
```

Requires Python 3.11 or newer.

## Examples

Describe every base table in `shop` and print the report:

```bash
mysql-describer \
  --username app \
  --password secret \
  --hostname db.example.com \
  --database shop
```

Describe two tables and write the report to a file. `--port` defaults to `3306`.

```bash
mysql-describer \
  --username app \
  --password secret \
  --hostname db.example.com \
  --port 3306 \
  --database shop \
  --tables customers,orders \
  --output schema.txt
```

A report for one table looks like this:

```text
Table: customers

Field | Type         | Null | Key | Default | Extra
------+--------------+------+-----+---------+------
id    | int          | NO   | PRI |         |
email | varchar(255) | NO   | UNI |         |
name  | varchar(100) | YES  |     |         |
```

Omit `--tables` to include every table the account can see with `SHOW TABLES`. Omit `--output` to print to the terminal.

<a href="https://github.com/the-lupaxa-project">
  <img src="https://raw.githubusercontent.com/the-lupaxa-project/brand-assets/master/logos/components/footer-for-child-orgs.svg" alt="The Lupaxa Project Footer" width="100%" />
</a>
