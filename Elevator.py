import random

class Simulator:
    def run(self):
        floorCount = int(input("Enter the number of floors: "))
        personCount = int(input("Enter the number of people: "))
        # gets the floor and person count from the user

        people = self.generatePeople(personCount, floorCount)
        # generates a list of all the people

        elevator = Elevator(floorCount)
        building = Building(floorCount, people, elevator)
        # initializes the building and elevator objects


        print("\nList of people in the building")
        print("---------------------------------------")
        for person in people:
            print("ID: ", person.id, "Current Floor: ", person.currentFloor, "Destination Floor: ", person.destinationFloor)
            # Goes through all the people and prints them all
        print("---------------------------------------\n")

        building.display()
        # prints the initial state

        finished = False

        while not finished:
            # Loops until everyone has reached their destination 
            building.operateElevator()
            building.display()
            finished = building.isFinished()
            #operates the elevator and displays it until the building is finished
            


    def generatePeople(self, personCount, floorCount):
        peopleList = []
        # creates a list for all of the people that will be generated
        for n in range(personCount):
            # loops through every person that should be generated
            startFloor = random.randint(1, floorCount)
            # sets the starting floor as a random int between 1 and the floor count
            endFloor = random.randint(1, floorCount)
            # sets the destination floor as a random int between 1 and the floor count
            
            while startFloor == endFloor:
                endFloor = random.randint(1, floorCount)
                # if the starting floor and ending floor are the same, will generate a new ending floor
                
            person = Person(n, startFloor, endFloor)
            # sets the id, starting floor, and destination floor to the person that is generated
            person.setWaiting(True)
            # sets the person as waiting
            peopleList.append(person)
            # adds the person to the list of all people
            
        return peopleList
        # returns the list of all the people


class Person:

    def __init__(self, id: int, currentFloor: int, destinationFloor: int):
        self.id = id
        self.currentFloor = currentFloor
        self.destinationFloor = destinationFloor
        self.inElevator = False
        self.isWaiting = False
        # sets all of the variables when the person is initialized
    
    def setCurrentFloor(self, floor):
        self.currentFloor = floor
        # allows the currentfloor to be set by other functions

    def setInElevator(self, flag):
        self.inElevator = flag
        # allows the inElevator to be set by other functions

    def setWaiting(self, flag):
        self.isWaiting = flag
        # allows the isWaiting to be set by other functions

    def __str__(self):
        if self.currentFloor == self.destinationFloor:
            return str(self.id) + "*"
        else:
            return str(self.id)
        # Returns a string of the person
        # If the person is on their destination floor, it will display a star by their name


class Elevator:

    def __init__(self, floorCount: int):
        self.floorCount = floorCount
        self.currentFloor = 1
        self.direction = "U"
        self.occupants = []
        # sets all of the variables when the elevator is initialized

    def move(self):
        if self.direction == "U":
            self.currentFloor += 1
        elif self.direction == "D":
            self.currentFloor -= 1
        # checks which direction the elevator is going and sets the currentFloor accordingly
            
        for person in self.occupants:
            person.setCurrentFloor(self.currentFloor)
        # Goes through all of the people in the elevator and sets their currentFloor to the elevators floor

    def personEntry(self, person):
        person.setInElevator(True)
        person.setWaiting(False)
        # sets the persons waiting to false and elevator status to true
        self.occupants.append(person)
        # adds the person into the elevator

    def personExit(self, person):
        person.setInElevator(False)
        # sets the persons elevator status to false
        self.occupants.remove(person)
        # removes the person from the elevator


class Building:

    def __init__(self, floorCount: int, people: list, elevator: Elevator):
        self.floorCount = floorCount
        self.people = people
        self.elevator = elevator
        # sets all of the variables when the building is initialized
        
    def operateElevator(self):
        for person in self.elevator.occupants[:]:
            # goes through all of the people in the elevator
            if person.destinationFloor == self.elevator.currentFloor:
                self.elevator.personExit(person)
                # if the persons destination is the same floor as the elevator, removes them from the elevator

        if self.elevator.currentFloor == self.floorCount:
            self.elevator.direction = "D"
            # if the elevator is at the top, sets the elevator direction to down
        elif self.elevator.currentFloor == 1:
            self.elevator.direction = "U"
            # if the elevator is at the bottom, sets the elevator direction to up
       

        for person in self.people:
            # goes through all the people
            if person.isWaiting and person.currentFloor == self.elevator.currentFloor:
                goingUp = person.destinationFloor > person.currentFloor
                # if the person is waiting and the elevator is on the same floor as them, 
                
                if (self.elevator.direction == "U" and goingUp) or (self.elevator.direction == "D" and not goingUp):
                    self.elevator.personEntry(person)
                    # if the elevator and person are going up or if the elevator and person are going down, adds the person to the elevator

        self.elevator.move()
        # moves the elevator

    def display(self):
        print("---------------------------------------")
        # prints a divider
        print("{:<10} {:<10} {:<10}".format("Floor", "Person", "Elevator"))
        # creates a space between every statement and prints the title of the display
        
        for floor in range(self.floorCount, 0, -1):
            # loops through all of the floors
            
            peopleOnFloor = []
            # creating a list of people on the floor
            
            for person in self.people:
                if person.currentFloor == floor and not person.inElevator:
                    peopleOnFloor.append(str(person)) 
                    # if a person is on that floor, they will be added to the list
            
            peopleStr = " ".join(peopleOnFloor)
            # creates a string of the people on the floor
            
            if self.elevator.currentFloor == floor:
                elevatorStr = "[ ]"
                # finds where the elevator is and documents it
            else:
                elevatorStr = ""

            print("---------------------------------------")
            # prints a divider
                
            print("{:<10} {:<10} {:<10}".format(floor, peopleStr, elevatorStr))
            # creates a space between every statement and prints the floor number, the people on the floor, and the elevator

            print("---------------------------------------")
            # prints a divider
        print('\n')
        # prints some empty lines after each elevator

    def isFinished(self):
        for person in self.people:
            # checks if theres any people who are not on their destination floor
            if person.currentFloor != person.destinationFloor or person.inElevator:
                return False
            # If someone's not on their destination floor or there is someone in the elevator, keep going
        return True
        # Finish when there is no one in the elevator and everyone is on their destination floor

if __name__ == "__main__":
    sim = Simulator()
    sim.run()
    # creates a simulator object and runs it