# -*- coding: utf-8 -*-

def display_inventory(player_inventory):
    '''
    Take a inventory dictionary for a player in a game and list them \
        in a formatted manner.

    Parameters
    ----------
    player_inventory : DICT
        Dictionary with keys naming items and values their quantity.

    Returns
    -------
    Printed list of items and their quantity if all inputs valid.
    If inputs not valid it returns the False boolean value.
    '''
    
    # Input value validations
    if not isinstance(player_inventory, dict):
        return False
    
    for k, v in player_inventory.items():
        if not isinstance(k, str):
            return False
        if not isinstance(v, int) or isinstance(v, bool):
            return False
        
    # Main function logic
    print("Inventory:")
    item_total = 0
    
    for k, v in player_inventory.items():
        print(str(v) + ' ' + str(k))
        item_total += v
        
    print("Total number of items: " + str(item_total))

stuff = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}

display_inventory(stuff)
