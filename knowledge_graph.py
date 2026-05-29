# Knowledge Graph Implementation


class KnowledgeGraph:
    def __init__(self):
        self.graph = {}

    def add_entity(self, entity):
        if entity not in self.graph:
            self.graph[entity] = []

    def add_relation(self, source, relation, target):
        self.add_entity(source)
        self.add_entity(target)
        self.graph[source].append((relation, target))

    def display(self):
        print("\nKnowledge Graph:")
        for entity in self.graph:
            for relation, target in self.graph[entity]:
                print(f"{entity} --[{relation}]--> {target}")

    def query(self, entity):
        if entity in self.graph:
            print(f"\nRelations of {entity}:")
            for relation, target in self.graph[entity]:
                print(f"{entity} --[{relation}]--> {target}")
        else:
            print("Entity not found.")


# Driver Program
kg = KnowledgeGraph()

# Add facts
kg.add_relation("John", "works_at", "OpenAI")
kg.add_relation("John", "lives_in", "Hyderabad")
kg.add_relation("OpenAI", "located_in", "USA")
kg.add_relation("USA", "has_city", "New York")

# Display KG
kg.display()

# Query an entity
kg.query("John")