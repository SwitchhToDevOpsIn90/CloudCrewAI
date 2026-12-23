# Playbook: AI SQL Chatbot (Natural Language to Database Queries)

**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: 2026-12-23 (PostgreSQL data-modifying WITH statements and the MySQL max_execution_time scope, from PostgreSQL and MySQL documentation excerpts; the PostgreSQL timeout and read-only settings, role grants and LLM provider behaviour were not checked)

## WHY

Non-technical stakeholders constantly need answers from a database but cannot write SQL, creating a permanent bottleneck where every question requires an engineer's time. A natural language interface removes that bottleneck entirely, letting anyone ask a plain English question and get a real answer from live data.

## WHAT This Playbook Delivers

A working chat interface where a user types a plain English question, an LLM converts it into a valid SQL query scoped to the actual database schema, the query executes against the real database, and results return in readable form — with safeguards preventing the AI from ever running a destructive query.

## Prerequisites

A database (PostgreSQL or MySQL) with a known, documented schema. API access to an LLM capable of code generation (Claude, GPT, or similar). A read-only database user specifically for this chatbot to connect through.

## Steps

1. Create a dedicated read-only database user for this chatbot's connection. This single step is the most important guardrail in the entire playbook — the chatbot should be structurally incapable of modifying data, not merely instructed not to.

2. Extract the actual database schema (table names, column names, types, and relationships) and provide it to the LLM as context with every request, so generated queries reference real columns rather than guessed ones.

3. Write a system prompt instructing the LLM to generate only SELECT statements, to never generate INSERT, UPDATE, DELETE, DROP, or ALTER under any framing, and to explain its reasoning for the query it writes.

4. Build the request flow: user types a question, the question plus schema context goes to the LLM, the LLM returns a SQL query, the application validates the query is a SELECT statement before executing it (a second layer of defense beyond the read-only database user). Checking only that the text starts with SELECT or WITH is not enough: PostgreSQL's documentation says INSERT, UPDATE and DELETE are allowed inside a WITH clause and run to completion whether or not the main query reads their output, so a query that begins with WITH and ends in SELECT can still delete rows. Parse the statement and reject any data-modifying part, and rely on the read-only user as the real barrier, then the query runs and results are formatted back to the user.

5. Add a query timeout and a maximum row limit on every executed query, so an accidentally expensive query (a full table scan on a massive table) cannot degrade the database for other users. In MySQL, max_execution_time applies only to read-only SELECT statements and is ignored for SELECTs inside stored programs or ones that call a function with side effects, so it is not a complete limit by itself.

6. Log every generated query alongside the natural language question that produced it, both for debugging incorrect results and for demonstrating exactly what the system did if ever questioned.

7. Test extensively with ambiguous and adversarial phrasing, including attempts to trick the LLM into generating a destructive statement through creative wording, confirming the read-only database user blocks it regardless of what the LLM outputs.

## Guardrail Check

The read-only database user is non-negotiable and must exist before this chatbot ever goes live, regardless of how confident the query-validation logic seems. Never grant this chatbot's database user write permissions under any circumstances, even temporarily for testing, since a testing shortcut here is exactly the kind of exception that causes real incidents.

## Reference Implementation

This is a genuinely novel build, not based on an existing Zero to Hero series. Reference OpenAI or Anthropic's official documentation for structured tool use / function calling patterns, and PostgreSQL or MySQL's official documentation for creating a properly scoped read-only role.

Not yet proven in this project: guidance only. No chatbot build, read-only role or query validator is recorded in devops-journey, and none of the steps above has been run here. The read-only role, the SELECT check, the timeout and row limit, and the adversarial tests are design requirements, not results. Record a real build, with the refused destructive attempt, before calling this proven.
