'''
Docstring for behavioural-designPatterns.memento
The Memento Pattern is a behavioral design pattern that allows an object to capture and externalize its internal state
without violating encapsulation, so that the object can be restored to this state later.

This means you can save the state of an object and restore it later, without modifying its internal state directly.
'''

# Bad/Non-Pattern Implementation

# Originator class: stores the current state of the resume
class ResumeEditor:
    def __init__(self):
        self.name = ""
        self.education = ""
        self.experience = ""
        self.skills = []

# ResumeSnapshot acts like a memento, but isn't encapsulated properly
class ResumeSnapshot:
    def __init__(self, editor):
        # Constructor: captures the current state from ResumeEditor
        self.name = editor.name
        self.education = editor.education
        self.experience = editor.experience
        self.skills = editor.skills.copy()  # Deep copy

    def restore(self, editor):
        # Restore function: applies the stored state back to ResumeEditor
        editor.name = self.name
        editor.education = self.education
        editor.experience = self.experience
        editor.skills = self.skills.copy()  # Deep copy

# Main driver to demonstrate snapshot creation and restoration
def main():
    editor = ResumeEditor()
    editor.name = "Alice"
    editor.education = "B.Tech in CS"
    editor.experience = "2 years at ABC Corp"
    editor.skills = ["Java", "SQL"]

    # Step 1: Create a snapshot before making changes
    snapshot = ResumeSnapshot(editor)

    # Step 2: Modify the resume
    editor.name = "Alice Johnson"
    editor.skills.append("Spring Boot")

    print("After changes:")
    print("Name:", editor.name)
    print("Skills:", editor.skills)

    # Step 3: Restore previous state using snapshot
    snapshot.restore(editor)

    print("\nAfter undo:")
    print("Name:", editor.name)
    print("Skills:", editor.skills)

if __name__ == "__main__":
    main()

# In the above non-pattern implementation, the ResumeSnapshot class exposes the internal state of the ResumeEditor directly.
# This violates the encapsulation principle of the Memento Pattern, as external classes can access and modify the internal 
# state of the ResumeEditor through the ResumeSnapshot.
# This makes the Memento Pattern less flexible and less reusable, as it requires tight coupling between 
# the ResumeEditor and ResumeSnapshot classes.

# Good/Pattern Implementation

# Originator with Memento inside
class ResumeEditor:
    def __init__(self):
        self._name = ""
        self._education = ""
        self._experience = ""
        self._skills = []

    def setName(self, name):
        self._name = name

    def setEducation(self, education):
        self._education = education

    def setExperience(self, experience):
        self._experience = experience

    def setSkills(self, skills):
        self._skills = skills

    def printResume(self):
        print("x:----- Resume -----")
        print("Name:", self._name)
        print("Education:", self._education)
        print("Experience:", self._experience)
        print("Skills:", self._skills)
        print("x:------------------")

    # Save the current state as a Memento
    def save(self):
        return self.Memento(self._name, self._education, self._experience, self._skills.copy())

    # Restore state from Memento
    def restore(self, memento):
        self._name = memento.getName()
        self._education = memento.getEducation()
        self._experience = memento.getExperience()
        self._skills = memento.getSkills()

    # Inner Memento class
    class Memento:
        def __init__(self, name, education, experience, skills):
            self.__name = name
            self.__education = education
            self.__experience = experience
            self.__skills = skills

        def getName(self):
            return self.__name

        def getEducation(self):
            return self.__education

        def getExperience(self):
            return self.__experience

        def getSkills(self):
            return self.__skills


# Caretaker
class ResumeHistory:
    def __init__(self):
        self.history = []

    def save(self, editor):
        self.history.append(editor.save())

    def undo(self, editor):
        if self.history:
            editor.restore(self.history.pop())


# Main driver
def main():
    editor = ResumeEditor()
    history = ResumeHistory()

    editor.setName("Alice")
    editor.setEducation("B.Tech CSE")
    editor.setExperience("Fresher")
    editor.setSkills(["Java", "DSA"])
    history.save(editor)

    editor.setExperience("SDE Intern at TUF+")
    editor.setSkills(["Java", "DSA", "LLD", "Spring Boot"])
    history.save(editor)

    editor.printResume()  # Shows updated experience
    print()

    history.undo(editor)
    editor.printResume()  # Shows resume after one undo
    print()

    history.undo(editor)
    editor.printResume()  # Shows resume after second undo (initial state)


if __name__ == "__main__":
    main()
