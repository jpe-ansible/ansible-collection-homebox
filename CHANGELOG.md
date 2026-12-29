# Changelog

## [0.2.3](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.2.2...v0.2.3) (2026-12-29)


### Bug Fixes

* **homebox:** read the status only when the service task ran ([#24](https://github.com/jpe-ansible/ansible-collection-homebox/issues/24)) ([72a70de](https://github.com/jpe-ansible/ansible-collection-homebox/commit/72a70dea47669266f9766e56101c14407d021e22))

## [0.2.2](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.2.1...v0.2.2) (2026-12-29)


### Bug Fixes

* **galaxy:** ship only the files of the collection ([#22](https://github.com/jpe-ansible/ansible-collection-homebox/issues/22)) ([50f6c0b](https://github.com/jpe-ansible/ansible-collection-homebox/commit/50f6c0b988b4cdc1c637039a46c4dba99b10727d))

## [0.2.1](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.2.0...v0.2.1) (2026-12-27)


### Performance

* **ci:** run Ansible lint once ([#20](https://github.com/jpe-ansible/ansible-collection-homebox/issues/20)) ([5156fbe](https://github.com/jpe-ansible/ansible-collection-homebox/commit/5156fbef76e3822fb6a41c126140ff9ff5e3d5b1))

## [0.2.0](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.1.4...v0.2.0) (2026-12-25)


### Features

* meet the Ansible collection requirements ([#18](https://github.com/jpe-ansible/ansible-collection-homebox/issues/18)) ([133f16a](https://github.com/jpe-ansible/ansible-collection-homebox/commit/133f16a97cd74fea96911f0340e630066543c2f2))

## [0.1.4](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.1.3...v0.1.4) (2026-12-25)


### Bug Fixes

* **homebox:** write uploads beside their target ([#15](https://github.com/jpe-ansible/ansible-collection-homebox/issues/15)) ([814c5b5](https://github.com/jpe-ansible/ansible-collection-homebox/commit/814c5b50f626390b892c4666429ed3ba82b5d102))

## [0.1.3](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.1.2...v0.1.3) (2026-12-24)


### Bug Fixes

* **homebox:** remove stale restic locks before pruning ([#13](https://github.com/jpe-ansible/ansible-collection-homebox/issues/13)) ([7541a1c](https://github.com/jpe-ansible/ansible-collection-homebox/commit/7541a1cc13ddd7572472e2adad68ed9cde7e739d))

## [0.1.2](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.1.1...v0.1.2) (2026-12-12)


### Bug Fixes

* **ci:** fail the merge gate when a run is cancelled ([60f1ae6](https://github.com/jpe-ansible/ansible-collection-homebox/commit/60f1ae6a8fcf389a16af6f13cbe9b0a62c2eede1))
* **ci:** fail the merge gate when a run is cancelled ([#7](https://github.com/jpe-ansible/ansible-collection-homebox/issues/7)) ([cd4c7e1](https://github.com/jpe-ansible/ansible-collection-homebox/commit/cd4c7e145f5431aea633b36d3216d908be0c4cba))

## [0.1.1](https://github.com/jpe-ansible/ansible-collection-homebox/compare/v0.1.0...v0.1.1) (2026-12-12)


### Bug Fixes

* **release:** publish releases instead of leaving them as drafts ([162ad4f](https://github.com/jpe-ansible/ansible-collection-homebox/commit/162ad4f1acb5621d00b3ab9d6e8718a17a231a57))
* **release:** publish releases instead of leaving them as drafts ([#5](https://github.com/jpe-ansible/ansible-collection-homebox/issues/5)) ([0213e59](https://github.com/jpe-ansible/ansible-collection-homebox/commit/0213e591670a8589e9cc7ab1481228f12e0b2845))

## 0.1.0 (2026-12-12)


### Features

* **homebox:** deploy Homebox as a native service with restic backups ([#2965](https://github.com/jpe-ansible/ansible-collection-homebox/issues/2965)) ([43c05a0](https://github.com/jpe-ansible/ansible-collection-homebox/commit/43c05a07e5c7f58440f9c8cd34179a34f930f600))
* **homebox:** mint and publish a service API key ([#3032](https://github.com/jpe-ansible/ansible-collection-homebox/issues/3032)) ([c9a1d02](https://github.com/jpe-ansible/ansible-collection-homebox/commit/c9a1d027250a3527fc6c36feecb194fa5fcdefe8))
* package the homebox role as the jacobpevans.homebox collection ([bb0cf1d](https://github.com/jpe-ansible/ansible-collection-homebox/commit/bb0cf1dcd3a9e521d8f5d56456db2c258219aaf0))
* package the homebox role as the jacobpevans.homebox collection ([#1](https://github.com/jpe-ansible/ansible-collection-homebox/issues/1)) ([d9208ff](https://github.com/jpe-ansible/ansible-collection-homebox/commit/d9208ff82b2e749ef55fc6d749c5f5bc706baa2a))
* **timers:** move backup and PBS jobs into the UTC maintenance window ([#3045](https://github.com/jpe-ansible/ansible-collection-homebox/issues/3045)) ([d1f89c5](https://github.com/jpe-ansible/ansible-collection-homebox/commit/d1f89c546363f2a76e97f04f76a94da301f01ead))


### Bug Fixes

* **ci:** fail the merge gate when any CI job fails ([3d71af0](https://github.com/jpe-ansible/ansible-collection-homebox/commit/3d71af0acef5dfafc27c5f5746c2f2ffe03f06c7))
* define every backup and admin variable and keep CI within policy ([39c04ec](https://github.com/jpe-ansible/ansible-collection-homebox/commit/39c04ec67a68028d44ec978e003cb1a57a8fc6a9))
* drop site details from the role metadata ([3a5225b](https://github.com/jpe-ansible/ansible-collection-homebox/commit/3a5225b89d2f057401cace0b2936c77fde9ff628))
* **homebox:** derive sign-up state from a first-account flag ([#3029](https://github.com/jpe-ansible/ansible-collection-homebox/issues/3029)) ([04d6027](https://github.com/jpe-ansible/ansible-collection-homebox/commit/04d6027550171f52245e92209acc223f24b4616a))
* **homebox:** report the API key mint and publish as changed ([#3035](https://github.com/jpe-ansible/ansible-collection-homebox/issues/3035)) ([6fccac4](https://github.com/jpe-ansible/ansible-collection-homebox/commit/6fccac456d7adea4c3afe216a273a723b3afc1c9))
* read the admin login from role variables and hide the store token ([713f8e2](https://github.com/jpe-ansible/ansible-collection-homebox/commit/713f8e2e95562fbf9f2a97ec3d211fbfb7226d5e))
* **restic:** set a cache directory for backup and check units ([#3028](https://github.com/jpe-ansible/ansible-collection-homebox/issues/3028)) ([475c543](https://github.com/jpe-ansible/ansible-collection-homebox/commit/475c5439ec9f792b18e2fc3e59562aabd7caadea))
* **roles:** give release downloads a 60 s timeout ([#3502](https://github.com/jpe-ansible/ansible-collection-homebox/issues/3502)) ([f7adb11](https://github.com/jpe-ansible/ansible-collection-homebox/commit/f7adb117e403e94beefa50f14500943b6859b073))
* skip the database dump for SQLite and name the usage section ([4a812eb](https://github.com/jpe-ansible/ansible-collection-homebox/commit/4a812eb223c527a19febc96ff57848fd3db2a014))

## Changelog

Release history is maintained by release-please.
