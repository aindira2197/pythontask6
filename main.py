class Actor:
    def __init__(self, name):
        self.name = name
        self.mailbox = []

    def send(self, message):
        self.mailbox.append(message)

    def receive(self):
        return self.mailbox.pop(0)

    def become(self, behavior):
        self.behavior = behavior

class Behavior:
    def __init__(self, name):
        self.name = name

    def execute(self, actor, message):
        print(f"{actor.name} {self.name} {message}")

class System:
    def __init__(self):
        self.actors = []

    def add_actor(self, actor):
        self.actors.append(actor)

    def run(self):
        for actor in self.actors:
            if actor.mailbox:
                message = actor.receive()
                if hasattr(actor, 'behavior'):
                    actor.behavior.execute(actor, message)

class HelloBehavior(Behavior):
    def execute(self, actor, message):
        print(f"Hello {message}")

class WorldBehavior(Behavior):
    def execute(self, actor, message):
        print(f"World {message}")

system = System()
actor1 = Actor("Actor1")
actor2 = Actor("Actor2")
behavior1 = HelloBehavior("Hello")
behavior2 = WorldBehavior("World")
actor1.become(behavior1)
actor2.become(behavior2)
actor1.send("John")
actor2.send("Alice")
system.add_actor(actor1)
system.add_actor(actor2)
system.run()
system.run()