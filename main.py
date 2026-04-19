class Actor:
    def __init__(self, name):
        self.name = name
        self.message_box = []

    def send_message(self, message, recipient):
        recipient.message_box.append((self, message))

    def receive_message(self):
        if self.message_box:
            return self.message_box.pop(0)
        else:
            return None

class System:
    def __init__(self):
        self.actors = {}

    def add_actor(self, actor):
        self.actors[actor.name] = actor

    def get_actor(self, name):
        return self.actors.get(name)

class Message:
    def __init__(self, content):
        self.content = content

system = System()
actor1 = Actor("Actor1")
actor2 = Actor("Actor2")

system.add_actor(actor1)
system.add_actor(actor2)

message = Message("Hello")
actor1.send_message(message, actor2)

received_message = actor2.receive_message()
if received_message:
    print(f"Actor2 received message from Actor1: {received_message[1].content}")

system2 = System()
actor3 = Actor("Actor3")
actor4 = Actor("Actor4")

system2.add_actor(actor3)
system2.add_actor(actor4)

actor3.send_message(Message("Hi"), actor4)
message_from_actor3 = actor4.receive_message()
print(f"Actor4 received message: {message_from_actor3[1].content}")

def test_actor_model():
    system = System()
    actor1 = Actor("Actor1")
    actor2 = Actor("Actor2")

    system.add_actor(actor1)
    system.add_actor(actor2)

    message = Message("Hello")
    actor1.send_message(message, actor2)

    received_message = actor2.receive_message()
    if received_message:
        return received_message[1].content

print(test_actor_model())

def test_system():
    system = System()
    actor1 = Actor("Actor1")
    actor2 = Actor("Actor2")

    system.add_actor(actor1)
    system.add_actor(actor2)

    message = Message("Hi")
    actor1.send_message(message, actor2)

    received_message = actor2.receive_message()
    if received_message:
        return received_message[1].content

print(test_system())

class Supervisor:
    def __init__(self):
        self.system = System()
        self.actors = []

    def add_actor(self, actor):
        self.system.add_actor(actor)
        self.actors.append(actor)

    def send_message(self, message, sender, recipient_name):
        recipient = self.system.get_actor(recipient_name)
        sender.send_message(message, recipient)

supervisor = Supervisor()
actor1 = Actor("Actor1")
actor2 = Actor("Actor2")

supervisor.add_actor(actor1)
supervisor.add_actor(actor2)

supervisor.send_message(Message("Hello"), actor1, "Actor2")
print(actor2.receive_message()[1].content)