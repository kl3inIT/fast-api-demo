import os

#$Env:MY_NAME = "Phan Hong Dat"
name = os.getenv("MY_NAME", "World")
print(f"Hello {name} from Python")