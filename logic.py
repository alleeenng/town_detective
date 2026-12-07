import game_data as gd

def get_all_clues():
    return [item for item in gd.CLUE_ITEMS.values() if item is not None]

def get_suspect_status(clues):
    return [f"{suspect_name} - виновен" if len(clues)>=gd.MIN_CLUES_TO_WIN 
            else f"{suspect_name} - чист" for suspect_name in gd.SUSPECTS]

def get_uninterviewed_witnesses():
    return [name for name in gd.SUSPECTS if name not in gd.interviewed]

def get_clue_descriptions(clues):
    return [f"Улика: {clue}" for clue in clues]