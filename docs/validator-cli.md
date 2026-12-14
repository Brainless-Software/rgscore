# Schema validation CLI tool

Library `rgscore` includes command line tool that can be used for schema validation. This is particularly useful when you want to construct addrMap
json file using an LLM agent such as Claude or OpenCode. 

This tool can be installed in the terminal using [uv](https://docs.astral.sh/uv/) (command line Python package manager). To install `uv` do following:

=== "macOS and Linux"

    ```commandline
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

=== "Windows"

    ```commandline
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    ```

Once `uv` is installed open a PowerShell window on Windows or Terminal on Linux or macOS and type

```shell
uv tool install rgscore
```

This will install command line application `validate_addrMap_json`.

```shell
usage: validate_addrMap_json [-h] [-s | regListFile]

Validates regList/addrMap json files.

positional arguments:
  regListFile        Positional argument: regList/addrMap file to validate

options:
  -h, --help         show this help message and exit
  -s, --show-schema  Prints out json schema used to validate input file
```

to update it to a latest version run

```shell
uv tool upgrade rgscore
```

A successful validation will look like so:

```shell
$ validate_addrMap_json regList.json 
regList.json - VALID
```

and failed one:

```shell
$ validate_addrMap_json regList.json
Error: 'class' is a required property

Failed validating 'required' in schema:
...
```