import tkinter as tk
from tkinter import messagebox, ttk

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("C++ & Python Quiz App")
        self.root.geometry("700x600")

        self.questions = self.get_questions()
        self.current_question = 0
        self.score = 0
        self.option_buttons = []

        # Create main frame
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Title
        self.title_label = tk.Label(self.main_frame, text="C++ & Python Quiz", font=("Arial", 20, "bold"))
        self.title_label.pack(pady=10)

        # Start quiz
        self.start_quiz()

    def get_questions(self):
        return [
            # Python Basics (1-25)
            {
                "question": "What is the output of print(2 + 3 * 4)?",
                "options": ["A) 20", "B) 14", "C) 24", "D) 11"],
                "answer": "B"
            },
            {
                "question": "Which of the following is a valid Python variable name?",
                "options": ["A) 2variable", "B) variable-name", "C) variable_name", "D) variable.name"],
                "answer": "C"
            },
            {
                "question": "What does the 'len()' function do in Python?",
                "options": ["A) Returns the length of a string/list", "B) Converts to lowercase", "C) Rounds a number", "D) Creates a list"],
                "answer": "A"
            },
            {
                "question": "How do you create a comment in Python?",
                "options": ["A) // comment", "B) /* comment */", "C) # comment", "D) <!-- comment -->"],
                "answer": "C"
            },
            {
                "question": "What is the correct way to declare a list in Python?",
                "options": ["A) list = (1, 2, 3)", "B) list = {1, 2, 3}", "C) list = [1, 2, 3]", "D) list = <1, 2, 3>"],
                "answer": "C"
            },
            {
                "question": "Which operator is used for exponentiation in Python?",
                "options": ["A) ^", "B) **", "C) //", "D) %"],
                "answer": "B"
            },
            {
                "question": "What does the 'if' statement do in Python?",
                "options": ["A) Loops through items", "B) Defines a function", "C) Makes a decision based on condition", "D) Imports a module"],
                "answer": "C"
            },
            {
                "question": "How do you get user input in Python?",
                "options": ["A) input()", "B) get()", "C) read()", "D) scan()"],
                "answer": "A"
            },
            {
                "question": "What is a tuple in Python?",
                "options": ["A) Mutable sequence", "B) Immutable sequence", "C) Dictionary", "D) Set"],
                "answer": "B"
            },
            {
                "question": "Which method adds an item to the end of a list?",
                "options": ["A) add()", "B) insert()", "C) append()", "D) extend()"],
                "answer": "C"
            },
            {
                "question": "What does 'elif' stand for in Python?",
                "options": ["A) else if", "B) else loop", "C) end if", "D) error if"],
                "answer": "A"
            },
            {
                "question": "How do you define a function in Python?",
                "options": ["A) function myFunc():", "B) def myFunc():", "C) func myFunc():", "D) define myFunc():"],
                "answer": "B"
            },
            {
                "question": "What is the range() function used for?",
                "options": ["A) String manipulation", "B) Generate sequences of numbers", "C) Mathematical calculations", "D) File operations"],
                "answer": "B"
            },
            {
                "question": "Which loop is used when you know the number of iterations?",
                "options": ["A) while loop", "B) for loop", "C) if loop", "D) do-while loop"],
                "answer": "B"
            },
            {
                "question": "What does the 'break' statement do?",
                "options": ["A) Continues to next iteration", "B) Exits the loop", "C) Restarts the loop", "D) Skips current iteration"],
                "answer": "B"
            },
            {
                "question": "How do you access the first element of a list?",
                "options": ["A) list[0]", "B) list[1]", "C) list.first()", "D) list.get(0)"],
                "answer": "A"
            },
            {
                "question": "What is a dictionary in Python?",
                "options": ["A) Ordered sequence", "B) Key-value pairs", "C) Mathematical set", "D) File type"],
                "answer": "B"
            },
            {
                "question": "Which operator checks for equality?",
                "options": ["A) =", "B) ==", "C) ===", "D) !="],
                "answer": "B"
            },
            {
                "question": "What does the 'return' statement do in a function?",
                "options": ["A) Prints output", "B) Exits function and returns value", "C) Continues execution", "D) Imports module"],
                "answer": "B"
            },
            {
                "question": "How do you import a module in Python?",
                "options": ["A) include module", "B) import module", "C) using module", "D) require module"],
                "answer": "B"
            },
            {
                "question": "What is string concatenation in Python?",
                "options": ["A) Adding numbers", "B) Joining strings together", "C) Splitting strings", "D) Converting to uppercase"],
                "answer": "B"
            },
            {
                "question": "Which method converts a string to uppercase?",
                "options": ["A) upper()", "B) uppercase()", "C) toUpper()", "D) capitalize()"],
                "answer": "A"
            },
            {
                "question": "What does the 'try-except' block handle?",
                "options": ["A) File operations", "B) Exceptions/errors", "C) Loops", "D) Functions"],
                "answer": "B"
            },
            {
                "question": "How do you create an empty list?",
                "options": ["A) list = {}", "B) list = []", "C) list = ()", "D) list = empty"],
                "answer": "B"
            },
            {
                "question": "What is the purpose of the 'pass' statement?",
                "options": ["A) Skips execution", "B) Placeholder for future code", "C) Ends program", "D) Imports module"],
                "answer": "B"
            },
            # C++ Basics (26-50)
            {
                "question": "What is the correct way to include the iostream header in C++?",
                "options": ["A) #include <iostream>", "B) #include 'iostream'", "C) include <iostream>", "D) import iostream"],
                "answer": "A"
            },
            {
                "question": "Which of the following is the correct main function signature in C++?",
                "options": ["A) void main()", "B) int main()", "C) main()", "D) int main(void)"],
                "answer": "B"
            },
            {
                "question": "What does 'cout' do in C++?",
                "options": ["A) Reads input", "B) Writes output to console", "C) Declares variables", "D) Defines functions"],
                "answer": "B"
            },
            {
                "question": "How do you declare an integer variable in C++?",
                "options": ["A) int x;", "B) integer x;", "C) var x;", "D) num x;"],
                "answer": "A"
            },
            {
                "question": "What is the correct syntax for a for loop in C++?",
                "options": ["A) for(int i = 0; i < 5; i++)", "B) for i in range(5):", "C) foreach(int i in list)", "D) loop(int i = 0; i < 5; i++)"],
                "answer": "A"
            },
            {
                "question": "Which operator is used for assignment in C++?",
                "options": ["A) ==", "B) =", "C) ===", "D) :="],
                "answer": "B"
            },
            {
                "question": "What does the 'cin' object do?",
                "options": ["A) Writes to console", "B) Reads from console input", "C) Declares variables", "D) Creates loops"],
                "answer": "B"
            },
            {
                "question": "How do you declare a constant in C++?",
                "options": ["A) const int x = 5;", "B) constant x = 5;", "C) final int x = 5;", "D) static int x = 5;"],
                "answer": "A"
            },
            {
                "question": "What is the size of an int data type in C++ (typically)?",
                "options": ["A) 1 byte", "B) 2 bytes", "C) 4 bytes", "D) 8 bytes"],
                "answer": "C"
            },
            {
                "question": "Which header file is needed for string operations in C++?",
                "options": ["A) <string>", "B) <cstring>", "C) <iostream>", "D) <sstream>"],
                "answer": "A"
            },
            {
                "question": "What does the '++' operator do?",
                "options": ["A) Decrements by 1", "B) Increments by 1", "C) Multiplies by 2", "D) Divides by 2"],
                "answer": "B"
            },
            {
                "question": "How do you declare a pointer in C++?",
                "options": ["A) int *ptr;", "B) pointer int ptr;", "C) ptr int*;", "D) int ptr*;"],
                "answer": "A"
            },
            {
                "question": "What is the correct way to allocate memory dynamically in C++?",
                "options": ["A) new int;", "B) malloc(sizeof(int));", "C) alloc int;", "D) create int;"],
                "answer": "A"
            },
            {
                "question": "Which of the following is a valid C++ comment?",
                "options": ["A) // comment", "B) /* comment */", "C) # comment", "D) Both A and B"],
                "answer": "D"
            },
            {
                "question": "What does the 'break' statement do in a switch case?",
                "options": ["A) Continues to next case", "B) Exits the switch statement", "C) Restarts the switch", "D) Skips current case"],
                "answer": "B"
            },
            {
                "question": "How do you define a class in C++?",
                "options": ["A) class MyClass {}", "B) Class MyClass {}", "C) define class MyClass {}", "D) struct MyClass {}"],
                "answer": "A"
            },
            {
                "question": "What is inheritance in C++?",
                "options": ["A) Creating multiple objects", "B) Deriving new classes from existing ones", "C) Memory management", "D) Function overloading"],
                "answer": "B"
            },
            {
                "question": "Which keyword is used to declare a virtual function?",
                "options": ["A) virtual", "B) abstract", "C) override", "D) interface"],
                "answer": "A"
            },
            {
                "question": "What does the 'this' pointer point to?",
                "options": ["A) Next object", "B) Previous object", "C) Current object", "D) Base class"],
                "answer": "C"
            },
            {
                "question": "How do you handle exceptions in C++?",
                "options": ["A) try-catch blocks", "B) if-else statements", "C) switch-case", "D) for loops"],
                "answer": "A"
            },
            {
                "question": "What is the STL in C++?",
                "options": ["A) Simple Template Library", "B) Standard Template Library", "C) System Template Library", "D) Static Template Library"],
                "answer": "B"
            },
            {
                "question": "Which container stores unique elements in sorted order?",
                "options": ["A) vector", "B) list", "C) set", "D) deque"],
                "answer": "C"
            },
            {
                "question": "What does the 'auto' keyword do in C++11?",
                "options": ["A) Declares automatic variables", "B) Infers variable type", "C) Creates arrays", "D) Defines functions"],
                "answer": "B"
            },
            {
                "question": "How do you declare a reference in C++?",
                "options": ["A) int &ref = x;", "B) reference int ref = x;", "C) int ref& = x;", "D) ref int = x;"],
                "answer": "A"
            },
            {
                "question": "What is function overloading?",
                "options": ["A) Multiple functions with same name but different parameters", "B) Functions calling each other", "C) Functions with same implementation", "D) Recursive functions"],
                "answer": "A"
            },
            {
                "question": "Which operator is used for member access?",
                "options": ["A) .", "B) ->", "C) ::", "D) All of the above"],
                "answer": "D"
            },
            # More Python (51-75)
            {
                "question": "What is the output of print('Hello' + 'World')?",
                "options": ["A) HelloWorld", "B) Hello World", "C) Error", "D) Hello+World"],
                "answer": "A"
            },
            {
                "question": "Which method removes the last element from a list?",
                "options": ["A) remove()", "B) pop()", "C) delete()", "D) clear()"],
                "answer": "B"
            },
            {
                "question": "What does the 'in' operator check?",
                "options": ["A) Type of variable", "B) Membership in sequence", "C) Value equality", "D) Reference equality"],
                "answer": "B"
            },
            {
                "question": "How do you create a dictionary?",
                "options": ["A) dict = {}", "B) dict = []", "C) dict = ()", "D) dict = <>"],
                "answer": "A"
            },
            {
                "question": "What is list comprehension?",
                "options": ["A) Creating lists in a concise way", "B) Understanding lists", "C) Compressing lists", "D) Sorting lists"],
                "answer": "A"
            },
            {
                "question": "Which function converts a string to an integer?",
                "options": ["A) str()", "B) int()", "C) float()", "D) bool()"],
                "answer": "B"
            },
            {
                "question": "What does the 'with' statement do?",
                "options": ["A) Creates loops", "B) Handles file operations safely", "C) Defines functions", "D) Makes decisions"],
                "answer": "B"
            },
            {
                "question": "How do you get the keys of a dictionary?",
                "options": ["A) dict.keys()", "B) dict.values()", "C) dict.items()", "D) dict.get()"],
                "answer": "A"
            },
            {
                "question": "What is the purpose of '__init__' method?",
                "options": ["A) Initialize class attributes", "B) Create objects", "C) Delete objects", "D) Compare objects"],
                "answer": "A"
            },
            {
                "question": "Which module is used for regular expressions?",
                "options": ["A) regex", "B) re", "C) regexp", "D) pattern"],
                "answer": "B"
            },
            {
                "question": "What does 'lambda' create?",
                "options": ["A) Classes", "B) Anonymous functions", "C) Lists", "D) Dictionaries"],
                "answer": "B"
            },
            {
                "question": "How do you handle command line arguments?",
                "options": ["A) sys.argv", "B) os.args", "C) cmd.args", "D) arg.list"],
                "answer": "A"
            },
            {
                "question": "What is the purpose of 'self' in class methods?",
                "options": ["A) Refers to current instance", "B) Creates new instance", "C) Deletes instance", "D) Compares instances"],
                "answer": "A"
            },
            {
                "question": "Which function reads entire file content?",
                "options": ["A) read()", "B) readline()", "C) readlines()", "D) readall()"],
                "answer": "A"
            },
            {
                "question": "What does 'is' operator check?",
                "options": ["A) Value equality", "B) Identity equality", "C) Type equality", "D) Reference equality"],
                "answer": "B"
            },
            {
                "question": "How do you create a set?",
                "options": ["A) set = {}", "B) set = []", "C) set = ()", "D) set = set()"],
                "answer": "D"
            },
            {
                "question": "What is the purpose of 'enumerate()'?",
                "options": ["A) Creates lists", "B) Returns index-value pairs", "C) Sorts items", "D) Reverses items"],
                "answer": "B"
            },
            {
                "question": "Which method joins list elements into string?",
                "options": ["A) join()", "B) split()", "C) concat()", "D) merge()"],
                "answer": "A"
            },
            {
                "question": "What does 'yield' keyword do?",
                "options": ["A) Returns value and pauses function", "B) Ends function", "C) Continues function", "D) Restarts function"],
                "answer": "A"
            },
            {
                "question": "How do you remove duplicates from list?",
                "options": ["A) list.remove()", "B) list(unique)", "C) list(set(list))", "D) list.distinct()"],
                "answer": "C"
            },
            {
                "question": "What is the purpose of 'zip()' function?",
                "options": ["A) Compresses data", "B) Combines iterables", "C) Splits data", "D) Filters data"],
                "answer": "B"
            },
            {
                "question": "Which module handles dates and times?",
                "options": ["A) time", "B) datetime", "C) calendar", "D) date"],
                "answer": "B"
            },
            {
                "question": "What does 'map()' function do?",
                "options": ["A) Creates maps", "B) Applies function to each item", "C) Filters items", "D) Reduces items"],
                "answer": "B"
            },
            {
                "question": "How do you check if file exists?",
                "options": ["A) os.path.exists()", "B) file.exists()", "C) path.exists()", "D) exists()"],
                "answer": "A"
            },
            {
                "question": "What is the purpose of 'filter()'?",
                "options": ["A) Filters unwanted items", "B) Maps items", "C) Reduces items", "D) Sorts items"],
                "answer": "A"
            },
            {
                "question": "Which function converts list to string?",
                "options": ["A) str()", "B) join()", "C) convert()", "D) tostring()"],
                "answer": "B"
            },
            # More C++ (76-100)
            {
                "question": "What is the size of a char in C++?",
                "options": ["A) 1 byte", "B) 2 bytes", "C) 4 bytes", "D) 8 bytes"],
                "answer": "A"
            },
            {
                "question": "Which header is needed for math functions?",
                "options": ["A) <math>", "B) <cmath>", "C) <iostream>", "D) <algorithm>"],
                "answer": "B"
            },
            {
                "question": "What does 'namespace' prevent?",
                "options": ["A) Memory leaks", "B) Name conflicts", "C) Compilation errors", "D) Runtime errors"],
                "answer": "B"
            },
            {
                "question": "How do you declare a 2D array?",
                "options": ["A) int arr[2][3];", "B) int arr(2,3);", "C) array<int,2,3> arr;", "D) vector<vector<int>> arr;"],
                "answer": "A"
            },
            {
                "question": "What is a constructor?",
                "options": ["A) Destroys objects", "B) Initializes objects", "C) Copies objects", "D) Compares objects"],
                "answer": "B"
            },
            {
                "question": "Which keyword makes class members private?",
                "options": ["A) private", "B) protected", "C) public", "D) internal"],
                "answer": "A"
            },
            {
                "question": "What does 'delete' operator do?",
                "options": ["A) Creates objects", "B) Deallocates memory", "C) Copies objects", "D) Initializes objects"],
                "answer": "B"
            },
            {
                "question": "How do you declare a friend function?",
                "options": ["A) friend void func();", "B) void friend func();", "C) func() friend;", "D) friend func() void;"],
                "answer": "A"
            },
            {
                "question": "What is polymorphism?",
                "options": ["A) Multiple inheritance", "B) One name, many forms", "C) Data hiding", "D) Memory management"],
                "answer": "B"
            },
            {
                "question": "Which operator overloads the + operator?",
                "options": ["A) operator+()", "B) overload+()", "C) add()", "D) plus()"],
                "answer": "A"
            },
            {
                "question": "What is a template in C++?",
                "options": ["A) HTML template", "B) Generic programming construct", "C) File template", "D) Class template only"],
                "answer": "B"
            },
            {
                "question": "How do you declare a vector?",
                "options": ["A) vector<int> v;", "B) int vector v;", "C) array<int> v;", "D) list<int> v;"],
                "answer": "A"
            },
            {
                "question": "What does 'const' member function guarantee?",
                "options": ["A) Function is constant", "B) Object is not modified", "C) Function returns constant", "D) Parameters are constant"],
                "answer": "B"
            },
            {
                "question": "Which cast is safest in C++?",
                "options": ["A) static_cast", "B) dynamic_cast", "C) reinterpret_cast", "D) const_cast"],
                "answer": "B"
            },
            {
                "question": "What is RAII?",
                "options": ["A) Random Access Immediate", "B) Resource Acquisition Is Initialization", "C) Runtime Array Initialization", "D) Recursive Algorithm Implementation"],
                "answer": "B"
            },
            {
                "question": "How do you declare a smart pointer?",
                "options": ["A) unique_ptr<int> p;", "B) smart_ptr<int> p;", "C) auto_ptr<int> p;", "D) ptr<int> p;"],
                "answer": "A"
            },
            {
                "question": "What does 'override' keyword do?",
                "options": ["A) Overrides base class method", "B) Prevents overriding", "C) Creates virtual method", "D) Hides method"],
                "answer": "A"
            },
            {
                "question": "Which container provides fastest lookup?",
                "options": ["A) vector", "B) list", "C) set", "D) unordered_map"],
                "answer": "D"
            },
            {
                "question": "What is move semantics?",
                "options": ["A) Moving objects physically", "B) Transferring resources efficiently", "C) Copying objects", "D) Deleting objects"],
                "answer": "B"
            },
            {
                "question": "How do you declare a lambda function?",
                "options": ["A) [](){}", "B) ()[]{}", "C) {}[]()", "D) lambda(){}"],
                "answer": "A"
            },
            {
                "question": "What is the purpose of 'constexpr'?",
                "options": ["A) Runtime evaluation", "B) Compile-time evaluation", "C) Dynamic evaluation", "D) Lazy evaluation"],
                "answer": "B"
            },
            {
                "question": "Which header provides algorithms?",
                "options": ["A) <algorithm>", "B) <algorithms>", "C) <algo>", "D) <alg>"],
                "answer": "A"
            },
            {
                "question": "What does 'noexcept' specify?",
                "options": ["A) Function throws exceptions", "B) Function doesn't throw exceptions", "C) Function catches exceptions", "D) Function handles exceptions"],
                "answer": "B"
            },
            {
                "question": "How do you declare a union?",
                "options": ["A) union MyUnion {}", "B) class MyUnion {}", "C) struct MyUnion {}", "D) enum MyUnion {}"],
                "answer": "A"
            },
            {
                "question": "What is the purpose of 'volatile' keyword?",
                "options": ["A) Prevents optimization", "B) Makes variable constant", "C) Creates temporary variable", "D) Deletes variable"],
                "answer": "A"
            },
            {
                "question": "Which preprocessor directive includes files?",
                "options": ["A) #include", "B) #define", "C) #ifdef", "D) #pragma"],
                "answer": "A"
            }
        ]

    def start_quiz(self):
        self.take_quiz()

    def take_quiz(self):
        # Clear main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        if self.current_question >= len(self.questions):
            self.show_results()
            return

        q = self.questions[self.current_question]

        # Question number and text
        tk.Label(self.main_frame, text=f"Question {self.current_question + 1} of {len(self.questions)}",
                 font=("Arial", 14, "bold")).pack(pady=(10, 5))
        tk.Label(self.main_frame, text=q["question"], font=("Arial", 12), wraplength=600).pack(pady=10)

        # Options frame
        options_frame = tk.Frame(self.main_frame)
        options_frame.pack(pady=10)

        self.option_buttons = []
        for i, option in enumerate(q["options"]):
            btn = tk.Button(options_frame, text=option, font=("Arial", 10),
                          width=40, height=2, bg="lightgray", relief="raised")
            btn.pack(pady=2)
            self.option_buttons.append(btn)

        # Answer input
        tk.Label(self.main_frame, text="Enter your answer (A/B/C/D):", font=("Arial", 12)).pack(pady=(20, 5))
        self.answer_var = tk.StringVar()
        self.answer_entry = tk.Entry(self.main_frame, textvariable=self.answer_var, font=("Arial", 12), width=10)
        self.answer_entry.pack(pady=5)
        self.answer_entry.focus()

        # Submit button
        self.submit_btn = tk.Button(self.main_frame, text="Submit Answer", command=self.submit_answer,
                                  font=("Arial", 12), bg="#2196F3", fg="white")
        self.submit_btn.pack(pady=20)

        # Bind Enter key to submit
        self.root.bind('<Return>', lambda e: self.submit_answer())

    def submit_answer(self):
        answer = self.answer_var.get().strip().upper()
        if not answer:
            messagebox.showerror("Error", "Please enter an answer (A/B/C/D).")
            return

        if answer not in ["A", "B", "C", "D"]:
            messagebox.showerror("Error", "Please enter A, B, C, or D.")
            return

        q = self.questions[self.current_question]
        correct_answer = q["answer"]

        # Highlight options
        for i, btn in enumerate(self.option_buttons):
            option_letter = chr(65 + i)  # A, B, C, D
            if option_letter == correct_answer:
                btn.config(bg="lightgreen", fg="black")
            elif option_letter == answer and answer != correct_answer:
                btn.config(bg="lightcoral", fg="black")
            else:
                btn.config(bg="lightgray", fg="black")

        # Check answer
        if answer == correct_answer:
            self.score += 1
            result_text = "Correct!"
            result_color = "green"
        else:
            result_text = f"Wrong! The correct answer is {correct_answer}) {q['options'][ord(correct_answer) - ord('A')]}"
            result_color = "red"

        # Show result
        result_label = tk.Label(self.main_frame, text=result_text, font=("Arial", 12, "bold"), fg=result_color)
        result_label.pack(pady=10)

        # Next button
        next_btn = tk.Button(self.main_frame, text="Next Question", command=self.next_question,
                           font=("Arial", 12), bg="#4CAF50", fg="white")
        next_btn.pack(pady=10)

        # Disable submit button
        self.submit_btn.config(state="disabled")
        self.answer_entry.config(state="disabled")

    def next_question(self):
        self.current_question += 1
        self.take_quiz()

    def show_results(self):
        # Clear main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        tk.Label(self.main_frame, text="Quiz Complete!", font=("Arial", 20, "bold")).pack(pady=20)
        tk.Label(self.main_frame, text=f"Your final score is: {self.score}/{len(self.questions)}",
                 font=("Arial", 16)).pack(pady=10)

        percentage = (self.score / len(self.questions)) * 100
        tk.Label(self.main_frame, text=f"Percentage: {percentage:.1f}%", font=("Arial", 14)).pack(pady=10)

        tk.Button(self.main_frame, text="Restart Quiz", command=self.restart_quiz,
                  font=("Arial", 12), bg="#2196F3", fg="white").pack(pady=20)

    def restart_quiz(self):
        self.current_question = 0
        self.score = 0
        self.take_quiz()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()

    def next_question(self):
        # Save current question
        self.questions[self.current_question]["question"] = self.question_var.get()
        for i, var in enumerate(self.option_vars):
            self.questions[self.current_question]["options"][i] = var.get()
        self.questions[self.current_question]["answer"] = self.answer_var.get().upper()

        # Check if question is complete
        if not self.questions[self.current_question]["question"].strip():
            messagebox.showerror("Error", "Please enter a question.")
            return
        if not all(option.strip() for option in self.questions[self.current_question]["options"]):
            messagebox.showerror("Error", "Please fill in all options.")
            return
        if self.questions[self.current_question]["answer"] not in ["A", "B", "C", "D"]:
            messagebox.showerror("Error", "Please enter a valid answer (A/B/C/D).")
            return

        self.current_question += 1
        self.create_question_screen()

    def previous_question(self):
        # Save current question
        self.questions[self.current_question]["question"] = self.question_var.get()
        for i, var in enumerate(self.option_vars):
            self.questions[self.current_question]["options"][i] = var.get()
        self.questions[self.current_question]["answer"] = self.answer_var.get().upper()

        self.current_question -= 1
        self.create_question_screen()

    def start_quiz(self):
        # Save current question
        self.questions[self.current_question]["question"] = self.question_var.get()
        for i, var in enumerate(self.option_vars):
            self.questions[self.current_question]["options"][i] = var.get()
        self.questions[self.current_question]["answer"] = self.answer_var.get().upper()

        # Check if question is complete
        if not self.questions[self.current_question]["question"].strip():
            messagebox.showerror("Error", "Please enter a question.")
            return
        if not all(option.strip() for option in self.questions[self.current_question]["options"]):
            messagebox.showerror("Error", "Please fill in all options.")
            return
        if self.questions[self.current_question]["answer"] not in ["A", "B", "C", "D"]:
            messagebox.showerror("Error", "Please enter a valid answer (A/B/C/D).")
            return

        self.current_question = 0
        self.score = 0
        self.take_quiz()

    def take_quiz(self):
        # Clear main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        if self.current_question >= len(self.questions):
            self.show_results()
            return

        q = self.questions[self.current_question]

        tk.Label(self.main_frame, text=f"Question {self.current_question + 1}", font=("Arial", 16, "bold")).pack(pady=10)
        tk.Label(self.main_frame, text=q["question"], font=("Arial", 12), wraplength=500).pack(pady=10)

        # Options as radio buttons
        self.selected_answer = tk.StringVar()
        for option in q["options"]:
            tk.Radiobutton(self.main_frame, text=option, variable=self.selected_answer,
                          value=option[0], font=("Arial", 10)).pack(anchor="w", padx=50, pady=2)

        # Submit button
        tk.Button(self.main_frame, text="Submit Answer", command=self.submit_answer,
                  font=("Arial", 12), bg="#4CAF50", fg="white").pack(pady=20)

    def submit_answer(self):
        if not self.selected_answer.get():
            messagebox.showerror("Error", "Please select an answer.")
            return

        q = self.questions[self.current_question]
        if self.selected_answer.get() == q["answer"]:
            self.score += 1
            messagebox.showinfo("Result", "Correct!")
        else:
            messagebox.showinfo("Result", f"Wrong! The correct answer is: {q['answer']}) {q['options'][ord(q['answer']) - ord('A')]}")

        self.current_question += 1
        self.take_quiz()

    def show_results(self):
        # Clear main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        tk.Label(self.main_frame, text="Quiz Complete!", font=("Arial", 20, "bold")).pack(pady=20)
        tk.Label(self.main_frame, text=f"Your final score is: {self.score}/{len(self.questions)}",
                 font=("Arial", 16)).pack(pady=10)

        percentage = (self.score / len(self.questions)) * 100
        tk.Label(self.main_frame, text=f"Percentage: {percentage:.1f}%", font=("Arial", 14)).pack(pady=10)

        tk.Button(self.main_frame, text="Create New Quiz", command=self.setup_screen,
                  font=("Arial", 12), bg="#2196F3", fg="white").pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()