import json
import logging
import os
from contextlib import contextmanager
from functools import cache
from logging.handlers import RotatingFileHandler
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import perf_counter

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
log = logging.getLogger("course")


class ActivityError(Exception):
    """A message safe to display without API payloads or secrets."""


def required(name):
    value = os.getenv(name, "").strip()
    if not value:
        raise ActivityError(f"Set {name} in the repository .env file.")
    return value


@cache
def client():
    return OpenAI(api_key=required("OPENAI_API_KEY"), timeout=60)


@contextmanager
def timed(label):
    start = perf_counter()
    try:
        yield
    except Exception:
        log.error("%s failed after %.2fs", label, perf_counter() - start)
        raise
    else:
        log.info("%s completed in %.2fs", label, perf_counter() - start)


def save_result(folder, filename, result):
    target = folder / "output" / filename
    data = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)
    try:
        target.parent.mkdir(exist_ok=True)
        with NamedTemporaryFile(dir=target.parent, delete=False, mode="w", encoding="utf-8") as tmp:
            tmp.write(data + "\n")
        Path(tmp.name).replace(target)
    except OSError as error:
        raise ActivityError(f"Could not save {target}. Check folder permissions and disk space.") from error
    log.info("Saved %s", target)


def run(script, main):
    folder = Path(script).resolve().parent
    log.setLevel(logging.INFO)
    log.propagate = False
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    log.addHandler(console)
    try:
        directory = folder / "logs"
        directory.mkdir(exist_ok=True)
        output = RotatingFileHandler(directory / f"{folder.name}.log",
                                     maxBytes=5 * 1024 * 1024, backupCount=3,
                                     encoding="utf-8")
        output.setFormatter(formatter)
        log.addHandler(output)
    except OSError:
        log.warning("Cannot write log file. Using console only.")

    try:
        log.info("Starting %s", folder.name)
        with timed("Total execution"):
            filename, result = main()
            save_result(folder, filename, result)
    except RateLimitError as error:
        hints = {
            "credit_balance_exhausted": "API credits exhausted. Check the billing balance for the key's organization.",
            "insufficient_quota": "Check API billing and usage limits before retrying.",
            "rate_limit_exceeded": "Request or token rate exceeded. Wait before retrying.",
        }
        log.error("OpenAI HTTP 429: %s", hints.get(error.code, "Check API billing and rate limits."))
        raise SystemExit(1) from None
    except ActivityError as error:
        log.error("%s", error)
        raise SystemExit(1) from None
    except Exception as error:
        # Provider exception messages may contain keys or request data.
        status = getattr(error, "status_code", None) or getattr(error, "status", None)
        detail = f" (HTTP {status})" if isinstance(status, int) else ""
        log.error("%s%s. Check inputs, credentials and service availability.",
                  type(error).__name__, detail)
        raise SystemExit(1) from None
    finally:
        for handler in log.handlers[:]:
            log.removeHandler(handler)
            handler.close()
