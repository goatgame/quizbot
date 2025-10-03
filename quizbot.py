import tkinter as tk
from tkinter import messagebox

quiz_data=[
    {'question':'How many NBA teams have won a champion ship in the last 20 years',
     'options':["7","11","10","9"],
     'answer':"10"
     },
         {'question':'Who has the most playoff games played of all time in the NBA',
     'options':["Kobe Bryant","Micheal Jordan","Kevin Durant","LeBron James"],
     'answer':"LeBron James"
     },
    {'question':'How many championships have the Miami Heat won all time', 
     'options':["5","3","2","4"],
     'answer':"3"
     },     
    {'question':'How many game winners has Robbert Horry made in his careeer',
     'options':["7","4","10","6"],
     'answer':"7"
     },
    {'question':'What was kyries first made shot',
     'options':["Three","Layup","Jump Shot","Freethrow"],
     'answer':"Jump shot"
     },
]
class QuizBot:
    def __init__(self,root):
        self.root=root
        self.root.title('QuizBot')
        self.root.geometry('500x400')
        self.score=0
        self.q_index=0
        self.selected_answer=tk.StringVar()
        self.chat_area=tk.Text(root,height=15,width=55,state="disabled",wrap='word')
        self.chat_area.pack(pady=10)
        self.options_frame=tk.Frame(root)
        self.options_frame.pack(pady=10)
        self.next_btn=tk.Button(root,text='Next', command= self.next_question)
        self.next_btn.pack(pady=10)

        self.show_question()

    def insert_chat(self,text):
         self.chat_area.config( state='normal')
         self.chat_area.insert(tk.END,text+'\n')
         self.chat_area.config(state='disabled')
         self.chat_area.see(tk.END)

    def show_question(self):
        for widget in self.options_frame.winfo_children():
            widget.destroy()
        if self.q_index<len(quiz_data):
            q_data=quiz_data[self.q_index]
            self.insert_chat(f'bot: {q_data['question']}')
            self.selected_answer.set(None)
            for option in q_data['options']:
                rb=tk.Radiobutton(self.options_frame,text=option,variable=self.selected_answer,value=option)
                rb.pack(anchor='w')
        else:
            self.show_result()
    def next_question(self):
        if self.q_index<len(quiz_data):
            selected=self.selected_answer.get()
            if selected=='':
                messagebox.showwarning('Warning, Please Select An Option')
                return
            q_data=quiz_data[self.q_index]
            if selected==q_data["answer"]:
                self.score+=1
                self.insert_chat('you:'+ selected)
                self.insert_chat('bot: correct')
            else:
                self.insert_chat('you:'+ selected)
                self.insert_chat(f'bot: wrong, correct answer is {q_data['answer']}')
            self.q_index+=1
            self.show_question()
    def show_result(self):
        self.insert_chat(f'bot: quiz over your score was {self.score}/{len(quiz_data)}')
        self.next_btn.config(state='disabled')

if __name__ == '__main__':
    root=tk.Tk()
    app=QuizBot(root)
    root.mainloop()

