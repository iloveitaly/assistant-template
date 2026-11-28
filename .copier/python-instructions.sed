# Git policy is maintained by ASSISTANT.md
/^- \*\*NEVER\*\* git commit changes\./d

# application-only test and migration instructions do not apply to standalone scripts
/pytest --ignore=tests\/integration/d
/pytest tests\/integration/d
/When debugging integration tests/d
/Do not attempt to create or run database migrations/d
/If you receive errors about missing migrations/d
/migrations\/versions\//d
/app\/generated\//d
/^\* Use SQLAlchemy for generating any SQL queries\.$/d

# standalone dependency guidance below owns package management
/^### Package Management$/,/^### Typing$/ {
    /^### Typing$/!d
}

s/ (like using `Any` for unresolvable types)//
s/brief inline comment/brief comment/
s/Pay careful attention to these instructions when running tests, generating database migrations, or otherwise figuring out how to operate this project:/Use repository commands and targeted pytest checks when working on these scripts:/
s/ This object can be found at `from app import log`\./ Configure the logger with `structlog_config` in standalone scripts./
