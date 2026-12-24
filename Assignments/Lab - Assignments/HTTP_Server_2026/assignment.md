# CS305 2026 Fall Assignment 1 - HTTP Server

**A Lightweight HTTP File Server Using Sockets**

## Introduction

Complete the provided Python framework to implement an HTTP/1.1 server using sockets, with request and response handling, static file serving, JSON submission, and single-range requests.

## Scope and Environment

### Required scope

Use cleartext HTTP/1.1. Process one request per TCP connection, close the connection after sending the response, and continue accepting new connections. Sequential request processing is sufficient.

The status codes used in this assignment are `200`, `206`, `400`, `404`, `405`, and `416`.

### Language and library restrictions

Use Python's standard library and sockets for HTTP communication, parsing, and response construction. Do not delegate these tasks to existing HTTP libraries, Web frameworks, or external Web servers, such as `http`, `urllib.request`, `requests`, or Flask.

The following modules may be used:

| Modules | Notes |
| --- | --- |
| `socket`, `re`, `json`, `pathlib`, `argparse` | No restrictions |
| `os` | File operations only; `os.system`, `os.popen`, `os.exec*`, and `os.spawn*` are not allowed |
| `threading`, `selectors`, `asyncio` | Allowed, but not needed for this assignment |
| Basic utility modules | For example `sys`, `typing`, `collections`, and `math` |

Course-provided test tools are exempt from these restrictions.

### Test input limits

| Item | Rule |
| --- | --- |
| Request line and methods | HTTP/1.1; uppercase GET, HEAD, and POST; OPTIONS checks the 405 response on known endpoints |
| Request target | Paths such as `/data/sample.txt`; no query string, fragment, or complete URL |
| Header section size | At most 8192 bytes, counting from the first request-line byte through the final `\r\n\r\n` |
| Request body | At most 64 KiB; GET/HEAD/OPTIONS have no body; POST supplies Content-Length, which may be 0 or have leading zeros |
| Static files | At most 1 MiB each, including empty and binary files; contents remain unchanged within each test scenario |
| File names | Single-level ASCII names containing letters, digits, dots, underscores, and hyphens; names do not begin or end with a dot, and recognized extensions are lowercase |
| Range numbers | Nonnegative decimal integers no greater than 2147483647; leading zeros are allowed, so `bytes=03-007` equals `bytes=3-7` |

1 KiB = 1024 bytes and 1 MiB = 1024 × 1024 bytes. Except for the explicitly listed error cases, requests are well formed. Host, Content-Length, and Range each occur at most once. Ignore unknown but syntactically valid ordinary fields.

## Framework

```text
./
├── main.py
├── framework.py
├── config.py
├── data/                 # Static files
├── sample_post.json
├── tests/                # Task tests and combined test runner
└── assignment.md
```

- `main.py`: startup entry, routes, and application handlers.
- `framework.py`: `HTTPRequest`, `HTTPResponse`, `HTTPServer`, and related classes.
- `config.py`: default settings, overridden by command-line arguments.

The framework provides argument parsing, the connection loop, error-handling entry points, routing, safe resource-path checks, and the `/__check` handler. Complete the communication, parsing, and application logic specified in each task, and preserve the existing resource-path checks.

## Common Response Rules

`SP` is a space, `CRLF` is `\r\n`, and `OWS` is optional spaces or tabs surrounding a field value.

Every response uses `HTTP/1.1` and includes one correct `Content-Length` and `Connection: close`. Use CRLF line endings and one blank line between the headers and body.

- Ordinary responses: Content-Length equals the number of body bytes actually sent.
- HEAD responses: send no body; on success, Content-Length equals the body length of the corresponding GET.
- Error responses: send an empty body with Content-Length 0; 416 also includes Content-Range, and 405 also includes Allow.

Date, Server, and HTML error pages are not required. Read and send binary content as raw bytes, without text conversion or line-based processing.

## Test Comparison Rules

Tests check status codes, the semantics of required fields, and body content:

- Field names are case-insensitive and field order is unrestricted; any syntactically valid reason phrase is accepted.
- Content-Type media types are case-insensitive; permitted parameters are specified in each task.
- Allow is compared as a set of methods.
- JSON is compared after parsing, allowing different whitespace and Unicode-escaping styles.

For the same resource or server state, GET and HEAD must use a consistent representation and length calculation. Message bodies in the examples below have no trailing newline.

---

# Tasks

| Task | Content | Points |
| --- | --- | ---: |
| Task 1 | HTTP message encapsulation/de-encapsulation and basic robustness | 30 |
| Task 2 | GET/HEAD static file serving | 25 |
| Task 3 | POST JSON storage and retrieval | 20 |
| Task 4 | Single-range file serving | 25 |
| **Total** | **Program functionality** | **100** |

## Task 1: HTTP Message Encapsulation and De-encapsulation (30 pts)

Complete the following methods to read HTTP requests and write responses:

```text
framework.py -> HTTPRequest.read_headers()
             -> HTTPRequest.get_header()
             -> HTTPRequest.read_message_body()
             -> HTTPResponse.write_all()
```

### 1.1 Header parsing

`read_headers()` reads from the socket through the header terminator `\r\n\r\n`, parses the request line and fields, and fills the method, request target, HTTP version, and headers. `get_header()` performs case-insensitive lookup.

A normal request line is `METHOD SP request-target SP HTTP/1.1`. Field names are case-insensitive, and field order may vary. Strip spaces and tabs surrounding field values, and ignore unknown valid ordinary fields. Host accepts a server address or name independently of the local bind address. Section 1.3 specifies how to handle missing and empty values.

### 1.2 Body reading

`read_message_body()` reads the complete body according to Content-Length and returns `bytes`, including body bytes already received with the headers. A length of 0 returns `b''`. Tests call this method once per request.

A single send may require multiple `recv()` calls to receive in full. A body may contain `\r\n`, `\r\n\r\n`, non-ASCII bytes, and zero bytes, so delimiters cannot determine where the body ends.

### 1.3 Response writing and errors

`write_all()` sends the status line, fields, blank line, and body from the response object, ensuring all required bytes are sent. You may use `sendall()` to send the complete response. A response to HEAD retains the correct length header and has no body bytes to send.

Return **400 with an empty body and Content-Length: 0** for the following errors, then close that connection and continue serving subsequent connections:

| Explicitly tested error | Example |
| --- | --- |
| Missing request-line component | Missing HTTP version |
| Missing Host or an empty value after trimming surrounding whitespace | No Host field, or `Host:   ` |
| A field line without a colon | `BadHeader` |
| Empty Content-Length or characters other than ASCII digits `0`–`9` | `-1`, `abc`, `1.5`, `+5`, or an empty value |

Only check that Host is present and nonempty. Each general message-error test contains one error.

If the peer ends its sending direction or disconnects before the headers or body are complete, discard the request, preserve the application state, and close the connection. Continue accepting new connections. Sending an error response in this situation is optional.

### 1.4 Course-provided independent check endpoint

Preserve the framework-provided `/__check` handler and its behavior. Route its requests through the shared parsing and communication methods you implement.

| Request | Expected behavior |
| --- | --- |
| GET `/__check` | 200; application/octet-stream; body is exactly `ready`, length 5 |
| HEAD `/__check` | 200; same type; Content-Length is 5, with no body sent |
| POST `/__check` | 200; application/octet-stream; body is byte-for-byte identical to the received request body |
| OPTIONS `/__check` | 405; Allow contains GET, HEAD, POST; empty body |

GET `/` and other unknown paths return 404.

### 1.5 Self-test example

```bash
curl --http1.1 -i http://127.0.0.1:8080/__check
```

```http
HTTP/1.1 200 OK
Connection: close
Content-Type: application/octet-stream
Content-Length: 5

ready
```

### 1.6 Grading and tests

| Group | Checks | Points |
| --- | --- | ---: |
| A01 | Normal request-line parsing, status line, and response construction | 5 |
| A02 | Field-name case, order, surrounding whitespace, unknown fields, and the 8 KiB size limit | 5 |
| A03 | Body framing, pre-read bytes, fragmented communication, binary and larger bodies | 10 |
| A04 | Specified 400 errors, early disconnection, no update from incomplete requests, and subsequent connections | 10 |

---

## Task 2: Basic Static Content Server (25 pts)

Complete `task2_data_handler()` in `main.py` to map `/data/<filename>` to a file in the directory specified by `--root`. For example, with `--root ./data`, `/data/sample.txt` corresponds to `data/sample.txt`.

### 2.1 GET and MIME types

A successful GET returns **200**, with a body identical to the file byte-for-byte and Content-Length equal to its size. Reading the entire file into memory is allowed. Set Content-Type according to the following table:

| Extension | Content-Type |
| --- | --- |
| `.txt` | `text/plain` |
| `.html` | `text/html` |
| `.js` | Either `application/javascript` or `text/javascript` |
| `.jpg` / `.jpeg` | `image/jpeg` |
| `.bin` and other extensions | `application/octet-stream` |

Text and JavaScript types may include `charset=utf-8`. The extension is the last dot and what follows it, so `archive.tar.txt` has extension `.txt`; a name without a dot (such as `README`) counts as another extension.

### 2.2 HEAD, empty files, and errors

HEAD returns the same status, Content-Type, and Content-Length as ordinary GET, but sends no body.

| Situation | Assignment requirement |
| --- | --- |
| GET an existing file | 200 and the entire file |
| HEAD an existing file | 200, full declared length, no body |
| GET/HEAD an empty file | 200, length 0, no body |
| GET/HEAD a missing file | 404, length 0, no body |
| POST/OPTIONS an existing static file | 405, Allow contains GET and HEAD, length 0, no body |
| Unknown path, `/`, or `/data/` with no file name | 404, length 0, no body |

### 2.3 Routing and handlers

The framework already routes `/data` to `task2_data_handler()`, allowing GET and HEAD.

URL paths are case-sensitive. `/__check` and `/post` use exact matching; for example, `/postabc` returns 404.

### 2.4 Self-test example

Let `data/sample.txt` contain these 16 ASCII bytes:

```text
0123456789abcdef
```

```bash
curl --http1.1 -i http://127.0.0.1:8080/data/sample.txt
curl --http1.1 -I http://127.0.0.1:8080/data/sample.txt
```

A valid GET response:

```http
HTTP/1.1 200 OK
Connection: close
Content-Type: text/plain
Content-Length: 16

0123456789abcdef
```

The corresponding HEAD response ends after the blank line, with no body:

```http
HTTP/1.1 200 OK
Connection: close
Content-Type: text/plain
Content-Length: 16

```

### 2.5 Grading and tests

| Group | Checks | Points |
| --- | --- | ---: |
| B01 | Complete text and binary file content, including larger files | 10 |
| B02 | Content-Type and byte-counted Content-Length | 5 |
| B03 | HEAD status, fields, and actual absence of body bytes | 5 |
| B04 | Empty files, 404, 405, and Allow | 5 |

---

## Task 3: Handle POST Requests (20 pts)

Complete `task3_json_handler()` in `main.py` to submit and retrieve JSON data at `/post`. Obtain the request body through Task 1's `read_message_body()`.

### 3.1 Data model

Store the most recently **successfully submitted** `data` string in the in-memory attribute `server.task3_data`, initialized to `""` at startup. Preserve the value across TCP connections and restore the initial value when the server process restarts.

### 3.2 POST `/post`

Test requests use `Content-Type: application/json`, optionally with `charset=utf-8`. The body is encoded in UTF-8 and may include leading and trailing whitespace and indented lines. For example:

```json
{
  "data": "hello",
  "extra": 123
}
```

After receiving and validating the complete JSON body, store the string value of `data` in `server.task3_data`, replacing the previous value and ignoring all other keys. On success, return **200 with an empty body and Content-Length: 0**.

Return **400 with an empty body and length 0**, without changing the last successfully stored value, for invalid UTF-8, invalid JSON, a non-object top level, a missing `data` key, or a non-string `data` value. An empty request body is also invalid JSON.

String tests include empty strings, Chinese characters, escaped newlines, and longer values. Additional keys may hold valid JSON values. Duplicate keys, non-standard numbers, unusually deep nesting, and unpaired UTF-16 surrogate escapes (such as a lone `\ud800`) are outside the test scope.

### 3.3 GET / HEAD `/post`

GET returns **200 and Content-Type: application/json**, with an object containing only `data`. The type may include `charset=utf-8`. For example:

```json
{"data":"hello"}
```

HEAD calculates Content-Length using the same serialization as GET for the same state and returns the same type and length, without a body. OPTIONS `/post` returns 405 with Allow containing GET, HEAD, POST, and an empty body.

Calculate Content-Length from the UTF-8 bytes of the serialized JSON. For example, the compact representations `{"data":""}` and `{"data":"中文"}` are 11 and 17 bytes respectively. With other valid whitespace or Unicode-escaping styles, use the actual output length.

### 3.4 Complete interaction example

The following POST body is 28 bytes in UTF-8:

```http
POST /post HTTP/1.1
Host: 127.0.0.1:8080
Connection: close
Content-Type: application/json
Content-Length: 28

{"data":"hello","extra":123}
```

```http
HTTP/1.1 200 OK
Connection: close
Content-Length: 0

```

After opening a new connection and sending GET `/post`, one valid response is:

```http
HTTP/1.1 200 OK
Connection: close
Content-Type: application/json
Content-Length: 16

{"data":"hello"}
```

You may save the request JSON as `sample_post.json` and use the following commands for self-testing:

```bash
curl --http1.1 -i -H "Content-Type: application/json" --data-binary @sample_post.json http://127.0.0.1:8080/post
curl --http1.1 -i http://127.0.0.1:8080/post
curl --http1.1 -I http://127.0.0.1:8080/post
```

### 3.5 Grading and tests

| Group | Checks | Points |
| --- | --- | ---: |
| C01 | Valid POST, ignoring extra keys, and the correct GET object | 5 |
| C02 | Initial value, replacement, persistence across connections, and HEAD | 5 |
| C03 | Empty, Chinese, and longer strings; invalid/incomplete submissions preserve state | 10 |

---

## Task 4: Single-Range File Serving (25 pts)

Extend `task2_data_handler()` to handle range requests for `/data/<filename>`. You may define helper functions as needed.

### 4.1 Meaning and supported forms

For GET requests to static files, support these two Range forms:

```http
Range: bytes=start-end
Range: bytes=start-
```

`start` and `end` are nonnegative decimal integers, with zero-based positions and both endpoints included. The unit name `bytes` is case-insensitive. General header parsing trims surrounding OWS. Supported forms contain no internal spaces, tabs, or commas.

For a static-file GET with file length `L`, apply these steps in order and stop once a response is determined:

1. Check the path and resource. Return 404 if the file does not exist.
2. If Range is absent or its value does not match either supported form above, perform ordinary GET.
3. For `bytes=start-end`, compare the original `start` and `end` from the request. If `start > end`, ignore Range and return ordinary GET (200, the complete file, and no Content-Range).
4. After the preceding checks, if `start >= L`, return 416 with an empty body, `Content-Length: 0`, and `Content-Range: bytes */L`.
5. Determine the actual end: `L - 1` for `bytes=start-`, or `min(end, L - 1)` for `bytes=start-end`.
6. Return 206 and the bytes in that inclusive interval. The fragment length is `actual_end - start + 1`. Section 4.2 specifies the response fields.

### 4.2 Successful 206 response

A supported, satisfiable range request returns **206 Partial Content**, including requests that cover the entire file. Include:

```text
Content-Range: bytes <actual-start>-<actual-end>/<full-file-length>
Content-Length: <number-of-bytes-in-the-fragment>
Content-Type: <same-type-as-the-original-file>
Connection: close
```

The body must match the corresponding original-file fragment byte-for-byte. The total length in Content-Range is the full file size in bytes. Content-Length is the size of the returned fragment in bytes.

### 4.3 Unsatisfiable range: 416

When Section 4.1 determines a 416 response, send an empty body, `Content-Length: 0`, and `Content-Range: bytes */L`. This also applies to empty files, where `L = 0`.

For example, a 16-byte file receiving `Range: bytes=16-` produces:

```http
HTTP/1.1 416 Range Not Satisfiable
Connection: close
Content-Range: bytes */16
Content-Length: 0

```

### 4.4 Cases in which Range is ignored

For GET requests to an existing file, ignore the following Range values in the order specified in Section 4.1. Return 200, the complete file and its Content-Length, with no Content-Range.

| Situation | Example |
| --- | --- |
| Suffix range | `bytes=-5` |
| Multiple ranges | `bytes=0-1,4-5` |
| Unknown unit | `items=0-1` |
| Non-numeric endpoints, signs, or other unsupported syntax | `bytes=a-b`, `bytes=+1-5` |
| Start greater than end | `bytes=7-3`, `bytes=20-10` |
| Empty value, both endpoints absent, or internal whitespace | Empty field value, `bytes=-`, `bytes=1 - 5` |

Range applies only to GET requests for `/data/<filename>`. Other methods and the `/post` and `/__check` endpoints ignore this field and use their own response rules, without Content-Range.

### 4.5 Request and response example

Using Task 2's 16-byte `sample.txt`:

```bash
curl --http1.1 -i -H "Range: bytes=3-7" http://127.0.0.1:8080/data/sample.txt
```

```http
HTTP/1.1 206 Partial Content
Connection: close
Content-Type: text/plain
Content-Range: bytes 3-7/16
Content-Length: 5

34567
```

### 4.6 Boundary-case reference table

Existing files in the following table contain `0123456789abcdef` (16 bytes). Missing-file cases are identified explicitly:

| Method and Range | Status | Content-Range | Body / declared length |
| --- | ---: | --- | --- |
| GET, no Range | 200 | Absent | Entire file / 16 |
| GET, `bytes=3-7` | 206 | `bytes 3-7/16` | `34567` / 5 |
| GET, `bytes=0-0` | 206 | `bytes 0-0/16` | `0` / 1 |
| GET, `bytes=15-15` | 206 | `bytes 15-15/16` | `f` / 1 |
| GET, `bytes=12-` | 206 | `bytes 12-15/16` | `cdef` / 4 |
| GET, `bytes=14-99` | 206 | `bytes 14-15/16` | `ef` / 2 |
| GET, `bytes=0-99` | 206 | `bytes 0-15/16` | Entire file / 16 |
| GET, `bytes=16-` | 416 | `bytes */16` | Empty / 0 |
| GET, `bytes=7-3` | 200 | Absent | Entire file / 16 |
| GET, `bytes=20-10` | 200 | Absent | Entire file / 16 |
| GET, `bytes=16-16` | 416 | `bytes */16` | Empty / 0 |
| GET, `bytes=-5` | 200 | Absent | Entire file / 16 |
| GET, `bytes=0-1,4-5` | 200 | Absent | Entire file / 16 |
| HEAD, `bytes=3-7` | 200 | Absent | No body / 16 |
| GET missing file, `bytes=0-1` | 404 | Absent | Empty / 0 |
| GET missing file, `bytes=20-10` | 404 | Absent | Empty / 0 |

Ordinary GET of an empty file returns 200 with Content-Length 0. For that file, `bytes=0-` and `bytes=0-0` return 416 with `Content-Range: bytes */0`. For `bytes=1-0`, apply step 3 of Section 4.1: ignore Range and return 200 with Content-Length 0 and no Content-Range.

### 4.7 Grading and tests

| Group | Checks | Points |
| --- | --- | ---: |
| D01 | Bounded single ranges, 206, Content-Range, and fragment contents, including valid unit case, surrounding whitespace, and leading zeros | 8 |
| D02 | Open-ended ranges | 5 |
| D03 | Single bytes, final bytes, end clipping, and full-file coverage | 4 |
| D04 | Out-of-bounds starts, empty files, and 416 | 4 |
| D05 | Other ignore rules, non-static endpoints, remaining HEAD cases, and 404 for missing files | 1 |
| D06 | When the start is out of bounds and greater than the end, ignore Range under step 3 of Section 4.1 instead of returning 416 | 2 |
| D07 | HEAD ignores a Range that would otherwise produce 206 or 416 | 1 |

---

# Running and Self-Testing

## Starting the Server

Run from the project root:

```bash
python main.py --host 0.0.0.0 --port 8080 --root ./data
```

The defaults are host `0.0.0.0`, port `8080`, and root `./data`. Running `python main.py` uses these defaults.

For local tests, use `http://127.0.0.1:8080`. On the OJ, the judge starts your server through `build_server(...).run()`, as described in “OJ Submission”.

Use the supplied `data/` and `sample_post.json` for self-testing.

## Public Tests

Start your server, then run the following command in another terminal:

```bash
python -m tests.TestAll --base-url http://127.0.0.1:8080 --data-dir ./data
```

Use `--task` to select task 1, 2, 3, or 4. For example, to check Task 4:

```bash
python -m tests.TestAll --base-url http://127.0.0.1:8080 --data-dir ./data --task 4
```

`--base-url` specifies the server address; `--data-dir` specifies the public resource directory used for local comparisons. The server and test client should use identical copies of the sample files.

---

# OJ Submission

Submit your work on the course OJ, the only submission channel. The OJ address and problem page are given in the course announcement.

## What to submit

The OJ problem page has two editors. Paste the complete contents of these files:

| Editor | File |
| --- | --- |
| `framework.py` | Your completed `framework.py` |
| `main.py` | Your completed `main.py` |

Do not submit `config.py`: the OJ supplies the `config.py` from the package. ZIP archives, `data/`, tests, and other files are not accepted. Put any helper code inside `framework.py` or `main.py`; a separate helper module would not exist on the OJ. `main.py` may keep `import config` and `from framework import ...`, because your two files and the package's `config.py` are placed in the same directory.

## How the OJ starts your server

The OJ does not run `python main.py`. It imports your `main.py` and calls `build_server(args).run()`, where `args` carries the judge's `host` and `port`, the root `./data`, and a client timeout.

| Requirement | Details |
| --- | --- |
| `build_server` | Keep its name, its `args` parameter, and the three routes it registers |
| Listening address | Listen on the `host` and `port` in `args`. The judge connects from another machine, so a server bound only to `127.0.0.1` or to a fixed port fails |
| Resource directory | Serve `/data/<filename>` from `./data` under the working directory, which the OJ prepares with course-provided files |
| `config.py` | Do not change it; the OJ always uses the package's version, and the tests assume its values |
| Import time | Importing `main.py` must not start a server or block |

## Checking before you submit

Copy your two files, the package's `config.py`, and `data/` into an empty directory, start the server there, and run the public tests from the project root. A leftover helper-module import then fails here as it would on the OJ:

```bash
mkdir ../oj_check
cp framework.py main.py config.py ../oj_check/
cp -r data ../oj_check/
cd ../oj_check
python main.py --host 0.0.0.0 --port 8080 --root ./data
```

## Submission results

You may submit more than once before the deadline; the course announcement specifies which submission counts. After each submission, the OJ shows the status and the total score.

| OJ status | Meaning |
| --- | --- |
| Accepted | Every test case passed |
| Wrong Answer | The server ran, but at least one test case failed |
| Runtime Error | The server did not answer `GET /__check` on the judge's `host:port`, for example because a TODO still raises `NotImplementedError`, a file raised an exception, or the server bound only to `127.0.0.1` |
| Compile Error | The submission was rejected before running, for example because of a prohibited import |

The OJ rejects some prohibited imports automatically. Passing that check does not make a library allowed; the restrictions in “Language and library restrictions” still apply.

Your program must not depend on the public Internet, personal absolute paths, or services running on your own computer.

---

# Grading

This assignment is worth 100 points, with group weights listed in the task tables. Cases within each group are equally weighted. A case earns credit only if all its checks pass.

```text
group_score = group_weight * passed_cases / total_cases
assignment_score = round(sum(group_scores), 2)
```

Do not round individual group scores; round only the final total to two decimal places. For example, passing 3 of 4 cases in D02, worth 5 points, earns 3.75 points for that group. Because of this, a submission that fails a few low-weight cases may show a score such as 99.97 with the status Wrong Answer.

Cases with startup failures, request timeouts, or incorrect responses receive 0 points. Platform, resource, or test-script errors are corrected and affected submissions rejudged.

Public tests are for self-checking. The OJ grades with an extended test suite within the scope of this specification.

---

# Grading Environment

The OJ runs your two files with the package's `config.py` in a Linux container with `./data` under the working directory, and sends HTTP requests to your server from a separate judge machine. Test cases run in sequence against the same server process, so the state of `/post` carries over between connections as Task 3 requires. During grading, the OJ also stops your server once and starts it again from the same submission, to check that `/post` returns to its initial value.

Grading uses Python 3.12 with the standard library only; develop and test with Python 3.12. Time and memory limits are shown on the OJ problem page.
