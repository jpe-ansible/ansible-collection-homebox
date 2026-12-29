# Homebox

Ansible collection that installs and configures the Homebox home inventory app as a native service with restic backups.

## Supported systems

| Role | Purpose | Systems |
| --- | --- | --- |
| [homebox](roles/homebox/README.md) | Installs and configures Homebox as a native service with restic backups. | Debian 12, Debian 13 |

Systems are those that the role metadata declares or a Molecule scenario runs.

The homebox role downloads an x86_64 binary archive.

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

Or build and install from source:

```sh
ansible-galaxy collection build
ansible-galaxy collection install ./jacobpevans-homebox-*.tar.gz
```

## Tested with

- ansible-core 2.21 and 2.22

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

## Support and contributing

- Report bugs and request features in [GitHub issues](https://github.com/jpe-ansible/ansible-collection-homebox/issues).
- This collection follows the [Ansible Code of Conduct](https://docs.ansible.com/ansible/latest/community/code_of_conduct.html).
- Releases follow semantic versioning; see [CHANGELOG.md](CHANGELOG.md) for release history.
- See the [Ansible collection contributor guide](https://docs.ansible.com/projects/ansible/latest/community/collection_contributors/index.html).

## License

Apache-2.0
