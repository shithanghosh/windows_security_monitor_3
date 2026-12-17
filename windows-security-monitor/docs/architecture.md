# Architecture Overview

Pipeline: Entrypoint (FastAPI) -> ExecutionContext -> ScanService -> Collectors -> Analyzers -> RuleEvaluator -> RiskAssessmentEngine -> RecommendationEngine -> Repositories (SQLite).

Business logic is invocation-independent and wired via app/bootstrap.py.
