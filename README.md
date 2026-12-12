# Homebox

Ansible collection that installs and configures the Homebox home inventory app as a native service with restic backups.

## Roles

| Role | Purpose |
| --- | --- |
| jacobpevans.homebox.homebox | Installs and configures Homebox as a native service with restic backups. |

## Install

Add this collection to `requirements.yml`:

```yaml
collections:
  - name: https://github.com/jpe-ansible/ansible-collection-homebox.git
    type: git
    version: v0
```

Backups (off by default, `homebox_backup_enabled`) also need `jacobpevans.platform` from
[ansible-collection-platform](https://github.com/jpe-ansible/ansible-collection-platform) at `v0`.

## Usage

```yaml
- name: Configure Homebox
  hosts: all
  roles:
    - jacobpevans.homebox.homebox
```

## Test

```sh
molecule test -s homebox
python -m pytest tests
```

## Licence

Apache-2.0
