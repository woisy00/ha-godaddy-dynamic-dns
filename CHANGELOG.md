# Changelog

## 1.4.1

- Replace GoDaddy API key and secret credentials with a Personal Access Token.
- Authenticate all GoDaddy DNS requests using the Bearer PAT header.
- Migrate existing entries to reconfigure with a PAT.

## 1.4.0

- Replace Sophos firewall discovery with a selectable public IP Home Assistant entity.
- Remove firewall URL, credentials, interface, TLS, and private CA settings.
- Rename WAN IP entities and state fields to public IP terminology.

## 1.3.0

- Replace target-domain and primary-record UI with a single FQDN managed-record
  list.
- Use the first configured hostname as the GoDaddy comparison anchor.
- Migrate existing entries to FQDN record lines on startup.

## 1.2.2

- Display stored firewall password, GoDaddy API key, and GoDaddy API secret
  values in the existing service Configure dialog.
- Remove the keep-existing secret marker behavior.

## 1.2.1

- Ensure firewall password, GoDaddy API key, and GoDaddy API secret replacement
  fields are visible in the existing service Configure dialog.
- Keep stored secrets unchanged when the visible replacement marker is submitted.

## 1.2.0

- Make the existing service Configure dialog a full maintenance form.
- Allow firewall, GoDaddy, target-domain, primary-record, polling, TTL, and
  managed-record settings to be changed without deleting the config entry.
- Preserve existing firewall and GoDaddy secrets when replacement fields are
  left blank.

## 1.1.0

- Support managed update records from multiple GoDaddy domains.
- Allow record lines in `NAME`, `FQDN`, or `DOMAIN,NAME` format.
- Keep backward compatibility with existing `A,NAME` and `A,DOMAIN,NAME` entries.
- Clarify that records can be added, edited, or deleted from the options form.

## 1.0.0

- Initial public release.
- Reads public IPv4 addresses from a selected Home Assistant entity.
- Updates configured GoDaddy `A` records after public address changes.
- Supports configurable polling and TTL.
- Provides status sensors, connectivity sensors, and manual action buttons.
