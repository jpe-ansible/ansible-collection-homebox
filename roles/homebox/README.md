# Homebox

Installs and configures Homebox as a native service. The role supports SQLite
or PostgreSQL and can configure scheduled restic backups.

## Usage

Use the collection role from a playbook:

```yaml
- name: Configure Homebox
  ansible.builtin.import_role:
    name: jacobpevans.homebox.homebox
```

For PostgreSQL, set `homebox_db_password` and `homebox_api_key_pepper` to
non-empty values. They are validated when `homebox_database_driver` is
`postgres`.

## Configuration

Set the role variables that match your service. The defaults include the
install paths, service port, database driver, API key settings, and backup
schedule. Sensitive values are not included in this document.
