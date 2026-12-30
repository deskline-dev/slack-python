# Slack API reference

All Slack calls go through Deskline unified dispatch:

```
POST /v1/platform/dispatch
{ "serviceId": "slack", "category": "lead",
  "resource": "<resource>", "operation": "<operation>",
  "consumerId": "<end user id>", "record": { }, "id": "<record id>",
  "limit": 25, "cursor": "<cursor>", "scopes": ["<resource>:read"] }
```

List responses carry `data` plus a `pagination` block with
`nextCursor` and `hasMore`. Errors use the shared Deskline
envelope: `code`, `message`, `fix`, `guideUrl`, and `details`
with a `requestId`.

## Resources

### leads

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_leads(limit=, cursor=), list_all_leads(), iterate_leads()` |
| get | `get_leads(record_id)` |
| create | `create_leads(record)` |
| update | `update_leads(record_id, record)` |
| void | `void_leads(record_id)` |
| delete | `delete_leads(record_id)` |
| batch | `batch_leads(records, item_operation=)` |

### contacts

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_contacts(limit=, cursor=), list_all_contacts(), iterate_contacts()` |
| get | `get_contacts(record_id)` |
| create | `create_contacts(record)` |
| update | `update_contacts(record_id, record)` |
| void | `void_contacts(record_id)` |
| delete | `delete_contacts(record_id)` |
| batch | `batch_contacts(records, item_operation=)` |

### companies

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_companies(limit=, cursor=), list_all_companies(), iterate_companies()` |
| get | `get_companies(record_id)` |
| create | `create_companies(record)` |
| update | `update_companies(record_id, record)` |
| void | `void_companies(record_id)` |
| delete | `delete_companies(record_id)` |
| batch | `batch_companies(records, item_operation=)` |

### notes

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_notes(limit=, cursor=), list_all_notes(), iterate_notes()` |
| get | `get_notes(record_id)` |
| create | `create_notes(record)` |
| update | `update_notes(record_id, record)` |
| void | `void_notes(record_id)` |
| delete | `delete_notes(record_id)` |
| batch | `batch_notes(records, item_operation=)` |

### channels

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_channels(limit=, cursor=), list_all_channels(), iterate_channels()` |
| get | `get_channels(record_id)` |
| create | `create_channels(record)` |
| update | `update_channels(record_id, record)` |
| void | `void_channels(record_id)` |
| delete | `delete_channels(record_id)` |
| batch | `batch_channels(records, item_operation=)` |

### messages

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_messages(limit=, cursor=), list_all_messages(), iterate_messages()` |
| get | `get_messages(record_id)` |
| create | `create_messages(record)` |
| update | `update_messages(record_id, record)` |
| void | `void_messages(record_id)` |
| delete | `delete_messages(record_id)` |
| batch | `batch_messages(records, item_operation=)` |

## Platform endpoints this client also uses

| Endpoint | Purpose |
| --- | --- |
| POST /v1/platform/dispatch | Every resource operation above |
| GET /v1/platform/coverage | Live coverage list for all connectors |
| GET /v1/end-users, POST /v1/end-users | End users for hosted connect |
| POST /v1/auth-sessions | Hosted connect sessions |
| GET /v1/webhook-endpoints, POST /v1/webhook-endpoints | Webhook endpoints |
| GET /health | Service health |
