import tkinter as tk

def log_sentence(event):
    # Get the current text from the box
    content = text_box.get("1.0", tk.END).strip()
    
    # Save it to a file
    with open("typed_sentences.txt", "a") as f:
        f.write(content + "\n")
    
    # Clear the text box for the next input
    text_box.delete("1.0", tk.END)

root = tk.Tk()
root.title("Sentence Logger")

text_box = tk.Text(root, width=50, height=5)
text_box.pack()

# Bind Enter key to log_sentence
root.bind("<Return>", log_sentence)

root.mainloop()
