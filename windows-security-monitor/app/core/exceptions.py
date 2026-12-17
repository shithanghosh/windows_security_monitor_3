class ServiceError(Exception):
    """Base application exception with stable error code and retry classification."""

    error_code: str = "INTERNAL_ERROR"
    retryable: bool = False

    def __init__(self, message: str, error_code: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        if error_code:
            self.error_code = error_code


class ValidationError(ServiceError):
    error_code = "VALIDATION_ERROR"
    retryable = False


class BusinessRuleError(ServiceError):
    error_code = "BUSINESS_RULE_ERROR"
    retryable = False


class ResourceNotFoundError(ServiceError):
    error_code = "RESOURCE_NOT_FOUND"
    retryable = False


class DependencyError(ServiceError):
    error_code = "DEPENDENCY_ERROR"
    retryable = True


class ProcessingError(ServiceError):
    error_code = "PROCESSING_ERROR"
    retryable = False


class TransientError(ServiceError):
    error_code = "TRANSIENT_ERROR"
    retryable = True


class PermanentError(ServiceError):
    error_code = "PERMANENT_ERROR"
    retryable = False
