---
title: Vessel
description: How the LychD application service starts, with and without PostgreSQL, and when it counts as alive or ready. Covers the memory and PostgreSQL profiles, the commands that start Vessel, apply migrations and run the worker, the container image contract, and the open questions for the first start.
icon: material/skull-scan
---

# :material-skull-scan: Vessel

> _Alive is not the same as ready._

!!! summary "Introduction"
    Vessel is the LychD application service, built with Litestar. It answers Altar's requests and starts with or without PostgreSQL. A separate worker process runs queued jobs from the same database.

!!! note "Design draft"
    This page records the first-start design for issue #19. Items marked as proposed wait for the team to confirm them. [Open questions](#open-questions) lists what is undecided.

## Profiles

Vessel's application factory, `lychd.app:create_app`, reads the settings and decides what to register.

| Profile | When | What Vessel registers |
| --- | --- | --- |
| Memory | No PostgreSQL setting is present, or the profile is set to `memory`. | HTTP routes only. No database and no [worker queue](../../covenants/14-workers.md#decision). |
| PostgreSQL | Any database URL or connection field is set. | The routes, the SQLAlchemy plugin and the worker queue. |

Vessel never needs a database to start. [Backend covenant](../../covenants/11-backend.md#decision)

## Starting

Litestar provides the server commands, and the `lychd` command keeps the local ones that work with the base package. [CLI covenant](../../covenants/19-cli.md#decision)

| Step | Command | Runs |
| --- | --- | --- |
| Migrate | `litestar database upgrade` | Once per release, before Vessel and the worker. Safe to repeat. |
| Serve | `litestar run` | Vessel. The listener address comes from `--host` and `--port`, or from `LITESTAR_HOST` and `LITESTAR_PORT`. |
| Work | `litestar queues run` | The worker, a separate process. |

Vessel does not apply migrations when it starts. Applying schema changes is a deployment step, so several Vessels can start together and the web process holds no schema-changing duty. [Workers covenant](../../covenants/14-workers.md#starting-the-worker)

Each command needs the `server` extra. The base `lychd` package stays light and prints how to install the extra when a server command is missing.

## Alive and ready

Two checks answer two questions.

| Check | Route | Answers | Depends on the database |
| --- | --- | --- | --- |
| Liveness | `GET /health` | Is the process serving requests? | No |
| Readiness | `GET /health/ready` (proposed) | Can this Vessel do its work? | Yes, when PostgreSQL is configured |

Readiness reports one of four states.

| State | Status | Meaning |
| --- | --- | --- |
| No database configured | 200 | Memory profile. Nothing else to check. |
| Ok | 200 | The database answers and its schema matches the code. |
| Database unreachable | 503 | The connection failed. The body names the host and port, never the URL or the password. |
| Migrations pending | 503 | The stored revision is older than the code. The body names the command that fixes it. |

An orchestrator must not stop Vessel because the database is down, so liveness never touches the database. A route change also needs regenerated Altar declarations. [Backend covenant](../../covenants/11-backend.md#decision)

## The worker

The worker starts only after the database accepts connections and the schema is current. Otherwise it exits non-zero and prints the reason, and the service manager restarts it. A small check command (proposed) runs before `litestar queues run` and shares its database probe with readiness. [Workers covenant](../../covenants/14-workers.md#decision)

## Container image

On Linux, the default Vessel is a rootless container. [Services covenant](../../covenants/08-services.md#vessel-image)

## Open questions

- Which Litestar commands does the image run, and is a LychD wrapper needed? The proposal is Litestar's own commands with `LITESTAR_APP` set in the image.
- Should the deployment writer also generate a worker unit and a one-shot migrate unit? Today it writes neither.
- If no `lychd.toml` is found in the mounted Codex directory, does Vessel warn or refuse to start? The proposal is to warn, since a fresh install starts on defaults.
- Which user does the image run as, and does it need a writable home directory? The deployment maps the host user into the container.
- Where does the image build and publish, and which Python version does it use?
