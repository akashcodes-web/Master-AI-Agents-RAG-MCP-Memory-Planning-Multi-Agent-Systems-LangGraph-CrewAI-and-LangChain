from memory import (
    create_database,
    save_memory,
    search_semantic_memories
)


create_database()

save_memory(
    "My name is Akash",
    "Nice to meet you, Pankaj."
)

save_memory(
    "I am learning Python.",
    "Python is useful for AI development."
)

save_memory(
    "I am also learning about Java",
    "Java is Object Oriented Programming Language"
)


results = search_semantic_memories(
    "What is my name"
)

print("\nRelevant Memories")
print("-----------------")

for result in results:
    print("\nScore:", result["score"])
    print("User:", result["user_message"])
    print("Assistant:", result["assistant_message"])
