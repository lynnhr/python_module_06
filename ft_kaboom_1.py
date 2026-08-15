if __name__ == "__main__":
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    import alchemy.grimoire.dark_spellbook
    result = alchemy.grimoire.dark_spellbook.dark_spell_record(
        'Doom', 'bats and frogs'
    )
    print(f"Testing record light spell: {result}")
