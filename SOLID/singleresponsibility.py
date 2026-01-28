'''''
Significance of SRP
Let us understand this with the example of TUF+ compiler. Currently, the TUF+ compiler does the following things:

Adds driver code
Performs syntax check
Runs code with already fed test cases
Stores the output in Database.
Returns the necessary output to the user

Now, implementing all the above functionalities in a single TUFplusCompiler class would violate the Single Responsibility Principle (SRP).

Instead, we can break it down into smaller classes, each with a single responsibility:
DriverCodeGenerator - Responsible for adding driver code.
SyntaxChecker - Responsible for performing syntax checks.
TestRunner - Responsible for running code with test cases.
DatabaseManager - Responsible for storing output in the database.
UserOutputHandler - Responsible for returning output to the user.

Another class named Coordinator can be added to coordinate between all these classes/modules.

'''''