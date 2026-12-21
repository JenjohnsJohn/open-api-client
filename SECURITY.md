# Security

Use the Security tab for private reporting when enabled, or request a private channel from the maintainer. Include the affected commit, runtime and a minimal synthetic example. Remove credentials, customer data and logs with identifiers.

## Deployment boundaries

Only local port 8765 and simple paths are supported. Start the companion mock server before get. Responses must be small JSON documents. One local writer. State and backup are plaintext. Keep private data and credentials out of both files.
