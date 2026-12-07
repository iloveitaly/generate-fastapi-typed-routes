# Changelog

## [0.6.0](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.5.0...v0.6.0) (2026-12-06)


### Features

* support strict ty type checking and PEP 561 ([2e37f62](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/2e37f6243e5cdfd2d1ec0e08b0feab17f6e2e522))


### Bug Fixes

* add py.typed, fix strict ty typing in generated routes, and replace pyright with ty ([2e37f62](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/2e37f6243e5cdfd2d1ec0e08b0feab17f6e2e522))

## [0.5.0](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.4.1...v0.5.0) (2026-11-02)


### Features

* bump minimum required Python version to 3.12 ([33e8870](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/33e88709158de746dda67d3d480de788919c6153))


### Bug Fixes

* **ci:** remove unused releases_created output check ([c8307ac](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/c8307ac570a5e3b00aa4b04cf046e4550f9dc69b))
* make beautiful-traceback optional for older Python versions ([4fbc46e](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/4fbc46e205693f01cd06ad4c15d7968b3a2e44ce))

## [0.4.1](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.4.0...v0.4.1) (2026-10-30)


### Bug Fixes

* **ci:** check plural releases_created output for publishing ([5b1c9df](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/5b1c9df7df704b24d2558a92c0ce54f78b977929))
* evaluate release_created output and sync uv.lock ([5b1c9df](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/5b1c9df7df704b24d2558a92c0ce54f78b977929))

## [0.4.0](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.3.4...v0.4.0) (2026-07-29)


### Features

* emit warnings when duplicate route names require unique IDs ([753bd4a](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/753bd4a11ee2e553cb2bb94b1ec648b8d483556c))
* **routes:** handle duplicate route names using FastAPI unique IDs ([22c61cc](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/22c61ccfaf0b102f494dd458633a80d7f6708266))

## [0.3.4](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.3.3...v0.3.4) (2026-07-28)


### Bug Fixes

* extract nested include_router routes on FastAPI ≥0.137 ([#10](https://github.com/iloveitaly/generate-fastapi-typed-routes/issues/10)) ([755a1f3](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/755a1f3eb7605034f4112e37e7db20f067a3c3ec))

## [0.3.3](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.3.2...v0.3.3) (2026-07-28)


### Bug Fixes

* pin FastAPI below 0.137 and add include_router extract tests ([#9](https://github.com/iloveitaly/generate-fastapi-typed-routes/issues/9)) ([0c2a1be](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/0c2a1befe2d0882b1c96ec0914d1d70c20155ecb))


### Documentation

* Fix command usage in README for FastAPI tool ([56061b4](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/56061b4164d0f0cdc066f8288d4a9d089d0496f2))
* Update README with example project and installation ([752f28b](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/752f28bcc4facbdc57564969e4b5716519b25778))

## [0.3.2](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.3.1...v0.3.2) (2026-01-28)


### Bug Fixes

* don't use subprocess approach, assume this is run in the environment ([c01ec02](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/c01ec0294db5078150e229faaaf67aa84c7f03ce))
* pass github token to release-please step ([2336077](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/233607732276dc4fe43da72682b93d5249cdffe5))

## [0.3.1](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.3.0...v0.3.1) (2026-01-27)


### Bug Fixes

* Add installation command for generate-fastapi-typed-routes ([ab7bb48](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/ab7bb48ec65e9482bd1864fc0392b17fe222d666))

## [0.3.0](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.2.0...v0.3.0) (2026-01-27)


### Features

* **cli:** add --directory/-d for custom app module path ([37737db](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/37737db196afa6ced994a0d3e367ed76393e5d78))

## [0.2.0](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.1.1...v0.2.0) (2026-01-27)


### Features

* format generated typed files with ruff after creation ([3eedb37](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/3eedb3722cfba94e1a63e6305acb5dbdfe88721a))

## [0.1.1](https://github.com/iloveitaly/generate-fastapi-typed-routes/compare/v0.1.0...v0.1.1) (2026-01-27)


### Documentation

* add MIT license to project ([fcef728](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/fcef7286205cff92d8362a48290d5ebcd9bca176))
* clarify usage and features in README, simplify example ([51f6fdb](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/51f6fdbf8363c72d287eeaa379f7ed40e33d67c6))

## 0.1.0 (2026-01-27)


### Features

* cli for generating typed url_path_for for fastapi routes ([4da4103](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/4da4103a6340f638ae2da868e0a5331e195ee50d))
* generate typed url_path_for functions for FastAPI apps ([567532c](https://github.com/iloveitaly/generate-fastapi-typed-routes/commit/567532c6e76fc755c7baa0b75359bc6c8e65f329))
