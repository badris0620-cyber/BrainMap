import customtkinter as ctk
import database

class BrainNotes:
	def __init__(self):
        	self.root = ctk.CTk()

        	self.root.title("Brain Map")
        	self.root.geometry("1100x700")
       	 	self.root.minsize(800, 500)
	
        	ctk.set_appearance_mode("dark")
       		ctk.set_default_color_theme("blue")
        	database.initialize_database()
        	self.current_note_id = None
        	self.current_note_id = None
        	self.save_job = None
        	self.is_loading_note = False

	def run(self):
        	self.root.mainloop()
		
if __name__ == "__main__":
    app = BrainNotes()
    app.run()
