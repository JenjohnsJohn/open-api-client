# open-api-client

Save and replay JSON GET requests to a loopback test server.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python app.py` with Python 3.12 from a fresh working directory. Commands use shell-style quoting. Enter one per line.

`save NAME /path | preview NAME | get NAME`

```text
save status /health
preview status
show
backup
quit
```

Expected last application result before show — `"GET /health"`. Restart in the same folder to reopen `open-api-client.json`. Use `backup` to replace the previous snapshot, then `restore` to replace current state with that snapshot. Restore only trusted local files.

## Limitations

Only local port 8765 and simple paths are supported. Start the companion mock server before get. Responses must be small JSON documents. One local writer. State and backup are plaintext. Keep private data and credentials out of both files.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
