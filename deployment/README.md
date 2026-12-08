# Optional deployment material

[Project home](../README.md) · [Pi-hole proposal](../docs/pihole-setup.md)

The [`pihole/`](pihole/) Compose files support deferred Pi-hole exploration.
NetGuard's current local application does not require them. Deployment and name-import
evaluation are separate from the delivered scan/report workflow.

Secrets, passwords and Pi-hole runtime data are excluded by `.gitignore`. Read the
[proposal and limitations](../docs/pihole-setup.md) before using this material;
these files are not an instruction to deploy automatically.
