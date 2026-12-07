# GoDaddy Dynamic DNS for Home Assistant

[![Latest release](https://img.shields.io/github/v/release/woisy00/ha-godaddy-dynamic-dns?display_name=tag&sort=semver)](https://github.com/woisy00/ha-godaddy-dynamic-dns/releases/latest)
[![HACS custom repository](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/docs/faq/custom_repositories/)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-Custom%20Integration-41BDF5.svg)](https://www.home-assistant.io/)
[![Release workflow](https://github.com/woisy00/ha-godaddy-dynamic-dns/actions/workflows/release.yml/badge.svg)](https://github.com/woisy00/ha-godaddy-dynamic-dns/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A Home Assistant custom integration that synchronizes GoDaddy `A` records
with the public IPv4 address from a selected Home Assistant entity.

## Features

- Reads the public IPv4 address from a selected Home Assistant entity.
- Stores the last observed public address.
- Contacts GoDaddy only after the public IP address changes or an update remains
  pending.
- Reads the first configured record directly from GoDaddy instead of using
  local DNS.
- Updates every configured record.
- Supports managed update records across multiple GoDaddy domains.
- Provides configurable polling interval and DNS TTL.
- Provides an independent ipify-based internet connectivity sensor.
- Includes manual check and force-update buttons.

## Installation

### HACS custom repository

1. Open HACS.
2. Add `https://github.com/woisy00/ha-godaddy-dynamic-dns` as a custom
   integration repository.
3. Install **GoDaddy Dynamic DNS for Home Assistant**.
4. Restart Home Assistant.

### Manual installation

Copy:

```text
custom_components/godaddy_dynamic_dns
```

to:

```text
/config/custom_components/godaddy_dynamic_dns
```

Restart Home Assistant, then open:

```text
Settings > Devices & services > Add integration
```

Search for **GoDaddy Dynamic DNS for Home Assistant**.

## Configuration

The setup flow requests:

- Public IP entity
- GoDaddy API URL and Personal Access Token (PAT)
- Records to update
- Polling interval
- DNS TTL

No public IP entity or record target is preconfigured.

After setup, open the integration's **Configure** dialog to change any of the
same settings without deleting the service.

Managed records can be added, edited, or deleted in **Configure**. Enter one
full hostname per line. Since only `A` records are supported, the record type
is implied.

```text
plex.example.net
camera.example.net
espforge.lab.example
ai.lab.example
```

The first hostname in the list is the GoDaddy comparison anchor. If the public IP
changes and that first record does not match the new public IP, all configured
records are updated.

Only IPv4 `A` records are currently supported. Existing installations are
migrated from the old target-domain layout to full hostnames automatically.

## Operation

During each polling interval:

1. Read the state of the selected public IP entity.
2. Check ipify for the independent **Internet online** sensor.
3. Compare the public IP address with the integration's stored value.
4. Stop without contacting GoDaddy when the public IP address is unchanged.
5. When changed, read the first configured record directly from GoDaddy.
6. Update all configured records when the first configured record differs.
7. Retain a pending change and retry if GoDaddy is unavailable.

**Check now** runs the normal polling flow immediately.

**Force update** writes the current public IP address to every configured
record without first reading the primary record from GoDaddy.

## Entities

Sensors:

- Public IP address
- Previous public IP address
- GoDaddy A record IP address
- Last update time
- Last update result
- Last IP change time
- Records updated
- Total updates performed
- Public IP source

Binary sensors:

- GoDaddy record in sync
- Internet online
- Public IP entity available
- GoDaddy API available

Buttons:

- Check now
- Force update

## Branding

Local branding files are included under `brand/`. Local custom-integration
branding requires Home Assistant 2026.3 or newer.

## Security

- Credentials are redacted from Home Assistant diagnostics.

## Version

The PAT needs permission to read and update DNS records in the GoDaddy Domains API.

Current release: `1.4.1`

## License

[MIT](LICENSE)
