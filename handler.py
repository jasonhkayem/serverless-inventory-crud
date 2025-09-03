from modules.items.controller import (
    create_item,
    delete_item,
    get_item,
    get_items,
    update_item
)

def create_item_handler(event, context):
    return create_item(event, context)

def get_item_handler(event, context):
    return get_item(event, context)

def get_items_handler(event, context):
    return get_items(event, context)

def update_item_handler(event, context):
    return update_item(event, context)

def delete_item_handler(event, context):
    return delete_item(event, context)