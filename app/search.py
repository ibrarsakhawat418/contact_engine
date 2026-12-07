class SearchIndex:
    """
    Small substring search index.

    Every substring of a contact's name, phone, and email is mapped
    to the IDs of contacts containing it. This supports searches such
    as 'ali', '3001', or 'gmail'.
    """

    def __init__(self):
        self.index = {}

    def build(self, contacts):
        self.index = {}
        for contact in contacts:
            searchable_text = (
                f"{contact.name.lower()} "
                f"{contact.phone.lower()} "
                f"{contact.email.lower()}"
            )
            searchable_text = " ".join(searchable_text.split())
            seen = set()
            for start in range(len(searchable_text)):
                for end in range(start + 1, len(searchable_text) + 1):
                    seen.add(searchable_text[start:end])
            for part in seen:
                self.index.setdefault(part, set()).add(contact.contact_id)

    def search_ids(self, query):
        query = " ".join(query.lower().split())
        if not query:
            return set()
        return set(self.index.get(query, set()))
