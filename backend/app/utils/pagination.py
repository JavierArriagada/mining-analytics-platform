"""Pagination utilities"""
from flask import request
from math import ceil

def paginate_query(query, page=None, per_page=None):
    """Paginate a SQLAlchemy query
    
    Returns: (items, pagination_meta)
    """
    if page is None:
        page = request.args.get('page', 1, type=int)
    if per_page is None:
        per_page = request.args.get('per_page', 20, type=int)
    
    # Limit per_page to prevent abuse
    per_page = min(per_page, 100)
    
    # Get total count
    total = query.count()
    
    # Calculate pages
    pages = ceil(total / per_page) if per_page > 0 else 0
    
    # Get items for current page
    items = query.limit(per_page).offset((page - 1) * per_page).all()
    
    pagination_meta = {
        'page': page,
        'per_page': per_page,
        'total': total,
        'pages': pages
    }
    
    return items, pagination_meta


def parse_date_filters():
    """Parse common date filters from request args
    
    Returns: (start_date, end_date) or (None, None)
    """
    from datetime import datetime
    
    start_str = request.args.get('start_date')
    end_str = request.args.get('end_date')
    
    try:
        start_date = datetime.fromisoformat(start_str) if start_str else None
        end_date = datetime.fromisoformat(end_str) if end_str else None
        return start_date, end_date
    except ValueError:
        return None, None
