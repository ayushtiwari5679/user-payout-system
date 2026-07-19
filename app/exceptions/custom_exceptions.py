class ValidationException(Exception):
    """Raised when input validation fails."""
    pass


class UserNotFoundException(Exception):
    """Raised when a user is not found."""
    pass


class InsufficientBalanceException(Exception):
    """Raised when user doesn't have enough balance."""
    pass