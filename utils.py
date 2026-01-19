"""
Utility functions for the Late Show API.
Provides validation and helper functions for common operations.
"""


def validate_rating(rating):
    """
    Validate appearance rating is within acceptable range.
    
    Args:
        rating: Rating value to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not isinstance(rating, int):
        return False, 'Rating must be an integer'
    if rating < 1 or rating > 5:
        return False, 'Rating must be between 1 and 5'
    return True, None


def validate_appearance_data(data):
    """
    Validate appearance creation request data.
    
    Args:
        data: Request data dictionary
        
    Returns:
        tuple: (is_valid, errors_list)
    """
    errors = []
    
    if not data:
        errors.append('Request body cannot be empty')
        return False, errors
    
    if 'rating' not in data:
        errors.append('Rating field is required')
    if 'episode_id' not in data:
        errors.append('Episode ID field is required')
    if 'guest_id' not in data:
        errors.append('Guest ID field is required')
    
    if errors:
        return False, errors
    
    is_valid, error_msg = validate_rating(data.get('rating'))
    if not is_valid:
        errors.append(error_msg)
    
    return len(errors) == 0, errors
