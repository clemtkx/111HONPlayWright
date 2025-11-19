import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import threading
import sys
import os
import math

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from playwrightES_automated import run_with_params as run_emergency_prescription
from playwrightearwax_automated import run_with_params as run_earwax
from playwrightitchyskin_automated import run_with_params as run_itchyskin
from playwrightconstipation_automated import run_with_params as run_constipation


class EmergencyPrescriptionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("NHS Emergency Prescription Form")
        self.root.geometry("750x820")
        self.root.resizable(False, False)
        
        # Color scheme - Greenish theme
        self.bg_color = "#F5FFF9"  # Very pale green - almost white
        self.header_bg = "#E8F5E9"  # Very faded light green
        self.accent_color = "#66BB6A"  # Soft green
        
        # Configure root background
        self.root.configure(bg=self.bg_color)
        
        # Style configuration
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure button styles with colors
        style.configure('TButton', background=self.accent_color, foreground='white', 
                       font=('Arial', 10, 'bold'), padding=8)
        style.map('TButton', background=[('active', '#4CAF50')])
        
        style.configure('Accent.TButton', background=self.accent_color, 
                       foreground='white', font=('Arial', 10, 'bold'), padding=8)
        style.map('Accent.TButton', background=[('active', '#4CAF50')])
        
        # Main frame with padding
        main_frame = ttk.Frame(root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        main_frame.configure(style='TFrame')
        
        # Header frame with medical symbol and title
        header_frame = tk.Frame(main_frame, bg=self.header_bg, relief=tk.RAISED, bd=2)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Medical symbol ⚕️ and cross ➕
        symbol_label = tk.Label(header_frame, text="⚕️ ➕", font=("Arial", 24), 
                               bg=self.header_bg, fg=self.accent_color)
        symbol_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Title
        title = tk.Label(header_frame, text="Honicknowle 111 Self-Triage", 
                        font=("Arial", 18, "bold"), bg=self.header_bg, 
                        fg="#2C3E50")
        title.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Progress indicator placeholder
        self.progress_frame = tk.Frame(main_frame, bg=self.bg_color)
        self.progress_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        # Canvas for spinner animation (hidden by default)
        self.progress_canvas = tk.Canvas(self.progress_frame, width=120, height=120, 
                                        bg=self.bg_color, highlightthickness=0)
        self.progress_label = tk.Label(self.progress_frame, text="", 
                                      font=("Arial", 10, "bold"), 
                                      bg=self.bg_color, fg=self.accent_color)
        
        # Spinner animation state
        self.spinner_active = False
        self.spinner_state = 0
        self.spinner_chars = ['|', '/', '—', '\\']
        
        # Row counter for easy management
        row = 2
        
        # ==================== PERSONAL INFORMATION ====================
        section_label = tk.Label(main_frame, text="Personal Information", 
                                font=("Arial", 12, "bold"), bg=self.bg_color,
                                fg=self.accent_color)
        section_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(10, 5))
        row += 1
        
        # Forename
        tk.Label(main_frame, text="Forename:", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.forename_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.forename_var, width=30, 
                font=("Arial", 10)).grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1
        
        # Surname
        tk.Label(main_frame, text="Surname:", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.surname_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.surname_var, width=30, 
                font=("Arial", 10)).grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1
        
        # Gender - Dropdown
        tk.Label(main_frame, text="Gender:", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.gender_var = tk.StringVar(value="Male")
        gender_combo = ttk.Combobox(main_frame, textvariable=self.gender_var, 
                                    values=["Male", "Female"], state="readonly", width=28)
        gender_combo.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1
        
        # ==================== DATE OF BIRTH ====================
        section_label = tk.Label(main_frame, text="Date of Birth", 
                                font=("Arial", 12, "bold"), bg=self.bg_color,
                                fg=self.accent_color)
        section_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(15, 5))
        row += 1
        
        # DOB Day
        tk.Label(main_frame, text="Day (1-31):", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.dob_day_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.dob_day_var, width=30, 
                font=("Arial", 10)).grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1
        
        # DOB Month
        tk.Label(main_frame, text="Month (1-12):", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.dob_month_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.dob_month_var, width=30, 
                font=("Arial", 10)).grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1
        
        # DOB Year
        tk.Label(main_frame, text="Year (YYYY):", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.dob_year_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.dob_year_var, width=30, 
                font=("Arial", 10)).grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1
        
        # Calculated Age (Display only)
        tk.Label(main_frame, text="Calculated Age:", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.age_display = tk.Label(main_frame, text="--", 
                                     font=("Arial", 11, "bold"), foreground="blue",
                                     bg=self.bg_color)
        self.age_display.grid(row=row, column=1, sticky=tk.W, pady=5)
        row += 1
        
        # ==================== POSTCODE ====================
        section_label = tk.Label(main_frame, text="Postcode Information", 
                                font=("Arial", 12, "bold"), bg=self.bg_color,
                                fg=self.accent_color)
        section_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(15, 5))
        row += 1
        
        # Home Postcode
        tk.Label(main_frame, text="Home Postcode:", bg=self.bg_color).grid(row=row, column=0, sticky=tk.W, pady=5)
        self.home_postcode_var = tk.StringVar()
        tk.Entry(main_frame, textvariable=self.home_postcode_var, width=30, 
                font=("Arial", 10)).grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1
        
        # ==================== BUTTONS ====================
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.grid(row=row, column=0, columnspan=2, pady=(20, 0), sticky=(tk.W, tk.E))
        
        # Clear button
        clear_btn = tk.Button(button_frame, text="Clear", command=self.clear_fields,
                             bg="#95A5A6", fg="white", font=("Arial", 10, "bold"),
                             padx=15, pady=8, relief=tk.RAISED, bd=3)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Earwax button with emoji
        earwax_btn = tk.Button(button_frame, text="👂 Earwax", command=self.submit_earwax,
                              bg="#27AE60", fg="white", font=("Arial", 10, "bold"),
                              padx=15, pady=8, relief=tk.RAISED, bd=3)
        earwax_btn.pack(side=tk.LEFT, padx=5)
        
        # Skin Infection button with emoji
        skin_btn = tk.Button(button_frame, text="🔴 Skin", command=self.submit_itchyskin,
                            bg="#E67E22", fg="white", font=("Arial", 10, "bold"),
                            padx=15, pady=8, relief=tk.RAISED, bd=3)
        skin_btn.pack(side=tk.LEFT, padx=5)
        
        # Constipation button with emoji
        constipation_btn = tk.Button(button_frame, text="💩 Constipation", command=self.submit_constipation,
                                    bg="#8E44AD", fg="white", font=("Arial", 10, "bold"),
                                    padx=15, pady=8, relief=tk.RAISED, bd=3)
        constipation_btn.pack(side=tk.LEFT, padx=5)
        
        # Emergency Prescription button with emoji
        emergency_btn = tk.Button(button_frame, text="💊 Emergency", command=self.submit_emergency,
                                 bg="#E74C3C", fg="white", font=("Arial", 10, "bold"),
                                 padx=15, pady=8, relief=tk.RAISED, bd=3)
        emergency_btn.pack(side=tk.RIGHT, padx=5)
        
        # ==================== FOOTER ====================
        footer_label = tk.Label(main_frame, text="Copyright Honicknowle Pharmacy", 
                               font=("Arial", 9, "italic"), bg=self.bg_color,
                               fg="#7F8C8D")
        footer_label.grid(row=row+1, column=0, columnspan=2, pady=(20, 0))
        
        # Configure grid weights for responsiveness
        main_frame.columnconfigure(1, weight=1)
    
    def draw_spinner(self):
        """Draw spinning tablet animation"""
        self.progress_canvas.delete("all")
        
        # Center coordinates
        center_x, center_y = 60, 60
        
        # Draw tablet emoji at top
        self.progress_canvas.create_text(
            center_x, center_y - 20,
            text="💊",
            font=("Arial", 32),
        )
        
        # Draw spinning line below tablet
        spinner_char = self.spinner_chars[self.spinner_state % len(self.spinner_chars)]
        self.progress_canvas.create_text(
            center_x, center_y + 25,
            text=spinner_char,
            font=("Arial", 24, "bold"),
            fill=self.accent_color
        )
    
    def animate_spinner(self):
        """Animate the spinner (called repeatedly)"""
        if self.spinner_active:
            self.spinner_state += 1
            self.draw_spinner()
            # Schedule next frame (200ms for smooth rotation)
            self.root.after(200, self.animate_spinner)
    
    def show_progress(self):
        """Show the spinner animation"""
        self.progress_canvas.pack()
        self.progress_label.pack()
        self.progress_label.config(text="Processing...")
        self.spinner_active = True
        self.spinner_state = 0
        self.animate_spinner()
    
    def hide_progress(self):
        """Hide the spinner animation"""
        self.spinner_active = False
        self.progress_canvas.pack_forget()
        self.progress_label.pack_forget()
    
    def update_progress(self, value):
        """Update progress (for completion)"""
        if value >= 100:
            self.root.after(0, self.hide_progress)
    
    def calculate_age(self):
        """Calculate age from date of birth"""
        try:
            day = int(self.dob_day_var.get())
            month = int(self.dob_month_var.get())
            year = int(self.dob_year_var.get())
            
            # Validate date
            if not (1 <= day <= 31):
                raise ValueError("Day must be between 1 and 31")
            if not (1 <= month <= 12):
                raise ValueError("Month must be between 1 and 12")
            if not (1900 <= year <= datetime.date.today().year):
                raise ValueError(f"Year must be between 1900 and {datetime.date.today().year}")
            
            dob = datetime.date(year, month, day)
            today = datetime.date.today()
            
            # Calculate age
            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            
            if age < 0:
                raise ValueError("Date of birth is in the future")
            
            self.age_display.config(text=str(age), foreground="green")
            return age
        
        except ValueError as e:
            messagebox.showerror("Invalid Date", f"Error calculating age: {str(e)}")
            self.age_display.config(text="Invalid", foreground="red")
            return None
    
    def clear_fields(self):
        """Clear all input fields"""
        self.forename_var.set("")
        self.surname_var.set("")
        self.gender_var.set("Male")
        self.dob_day_var.set("")
        self.dob_month_var.set("")
        self.dob_year_var.set("")
        self.home_postcode_var.set("")
        self.age_display.config(text="--", foreground="blue")
    
    def submit_emergency(self):
        """Validate and submit form for Emergency Prescription pathway"""
        # Validation
        if not self.forename_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a forename")
            return
        
        if not self.surname_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a surname")
            return
        
        if not self.dob_day_var.get() or not self.dob_month_var.get() or not self.dob_year_var.get():
            messagebox.showerror("Validation Error", "Please enter complete date of birth")
            return
        
        if not self.home_postcode_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter home postcode")
            return
        
        # Calculate age
        age = self.calculate_age()
        if age is None:
            return
        
        # Collect data
        data = {
            'forename': self.forename_var.get().strip(),
            'surname': self.surname_var.get().strip(),
            'gender': self.gender_var.get(),
            'dob_day': self.dob_day_var.get(),
            'dob_month': self.dob_month_var.get(),
            'dob_year': self.dob_year_var.get(),
            'age': age,
            'home_postcode': self.home_postcode_var.get().strip(),
            'pathway': 'emergency'
        }
        
        # Show confirmation
        confirmation_message = f"""
Forename: {data['forename']}
Surname: {data['surname']}
Gender: {data['gender']}
Date of Birth: {data['dob_day']}/{data['dob_month']}/{data['dob_year']}
Calculated Age: {data['age']}
Home Postcode: {data['home_postcode']}

Proceed with EMERGENCY PRESCRIPTION submission?
        """
        
        if messagebox.askyesno("Confirm Submission", confirmation_message):
            # Run in background thread to prevent GUI freezing
            thread = threading.Thread(target=self._run_automation, args=(data,), daemon=True)
            thread.start()
    
    def submit_earwax(self):
        """Validate and submit form for Earwax pathway"""
        # Validation
        if not self.forename_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a forename")
            return
        
        if not self.surname_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a surname")
            return
        
        if not self.dob_day_var.get() or not self.dob_month_var.get() or not self.dob_year_var.get():
            messagebox.showerror("Validation Error", "Please enter complete date of birth")
            return
        
        if not self.home_postcode_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter home postcode")
            return
        
        # Calculate age
        age = self.calculate_age()
        if age is None:
            return
        
        # Collect data
        data = {
            'forename': self.forename_var.get().strip(),
            'surname': self.surname_var.get().strip(),
            'gender': self.gender_var.get(),
            'dob_day': self.dob_day_var.get(),
            'dob_month': self.dob_month_var.get(),
            'dob_year': self.dob_year_var.get(),
            'age': age,
            'home_postcode': self.home_postcode_var.get().strip(),
            'pathway': 'earwax'
        }
        
        # Show confirmation
        confirmation_message = f"""
Forename: {data['forename']}
Surname: {data['surname']}
Gender: {data['gender']}
Date of Birth: {data['dob_day']}/{data['dob_month']}/{data['dob_year']}
Calculated Age: {data['age']}
Home Postcode: {data['home_postcode']}

Proceed with EARWAX PATHWAY submission?
        """
        
        if messagebox.askyesno("Confirm Submission", confirmation_message):
            # Run in background thread to prevent GUI freezing
            thread = threading.Thread(target=self._run_automation, args=(data,), daemon=True)
            thread.start()
    
    def submit_itchyskin(self):
        """Validate and submit form for Itchy Skin pathway"""
        # Validation
        if not self.forename_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a forename")
            return
        
        if not self.surname_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a surname")
            return
        
        if not self.dob_day_var.get() or not self.dob_month_var.get() or not self.dob_year_var.get():
            messagebox.showerror("Validation Error", "Please enter complete date of birth")
            return
        
        if not self.home_postcode_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter home postcode")
            return
        
        # Calculate age
        age = self.calculate_age()
        if age is None:
            return
        
        # Collect data
        data = {
            'forename': self.forename_var.get().strip(),
            'surname': self.surname_var.get().strip(),
            'gender': self.gender_var.get(),
            'dob_day': self.dob_day_var.get(),
            'dob_month': self.dob_month_var.get(),
            'dob_year': self.dob_year_var.get(),
            'age': age,
            'home_postcode': self.home_postcode_var.get().strip(),
            'pathway': 'itchyskin'
        }
        
        # Show confirmation
        confirmation_message = f"""
Forename: {data['forename']}
Surname: {data['surname']}
Gender: {data['gender']}
Date of Birth: {data['dob_day']}/{data['dob_month']}/{data['dob_year']}
Calculated Age: {data['age']}
Home Postcode: {data['home_postcode']}

Proceed with ITCHY SKIN PATHWAY submission?
        """
        
        if messagebox.askyesno("Confirm Submission", confirmation_message):
            # Run in background thread to prevent GUI freezing
            thread = threading.Thread(target=self._run_automation, args=(data,), daemon=True)
            thread.start()
    
    def submit_constipation(self):
        """Validate and submit form for Constipation pathway"""
        # Validation
        if not self.forename_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a forename")
            return
        
        if not self.surname_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter a surname")
            return
        
        if not self.dob_day_var.get() or not self.dob_month_var.get() or not self.dob_year_var.get():
            messagebox.showerror("Validation Error", "Please enter complete date of birth")
            return
        
        if not self.home_postcode_var.get().strip():
            messagebox.showerror("Validation Error", "Please enter home postcode")
            return
        
        # Calculate age
        age = self.calculate_age()
        if age is None:
            return
        
        # Collect data
        data = {
            'forename': self.forename_var.get().strip(),
            'surname': self.surname_var.get().strip(),
            'gender': self.gender_var.get(),
            'dob_day': self.dob_day_var.get(),
            'dob_month': self.dob_month_var.get(),
            'dob_year': self.dob_year_var.get(),
            'age': age,
            'home_postcode': self.home_postcode_var.get().strip(),
            'pathway': 'constipation'
        }
        
        # Show confirmation
        confirmation_message = f"""
Forename: {data['forename']}
Surname: {data['surname']}
Gender: {data['gender']}
Date of Birth: {data['dob_day']}/{data['dob_month']}/{data['dob_year']}
Calculated Age: {data['age']}
Home Postcode: {data['home_postcode']}

Proceed with CONSTIPATION PATHWAY submission?
        """
        
        if messagebox.askyesno("Confirm Submission", confirmation_message):
            # Run in background thread to prevent GUI freezing
            thread = threading.Thread(target=self._run_automation, args=(data,), daemon=True)
            thread.start()
    
    def _run_automation(self, data):
        """Run the appropriate Playwright automation with the provided data"""
        try:
            pathway = data.pop('pathway')
            
            # Show spinner animation
            self.root.after(0, self.show_progress)
            
            if pathway == 'emergency':
                messagebox.showinfo("Process Starting", 
                                  "Starting NHS Emergency Prescription automation.\n"
                                  "Please do not close the browser window.")
                
                # Run automation (spinner animates during execution)
                run_emergency_prescription(**data)
                
                # Show completion
                self.update_progress(100)
                
                messagebox.showinfo("Success", 
                                  "NHS Emergency Prescription form completed successfully!")
            
            elif pathway == 'earwax':
                messagebox.showinfo("Process Starting", 
                                  "Starting NHS Earwax Pathway automation.\n"
                                  "Please do not close the browser window.")
                
                # Run automation (spinner animates during execution)
                run_earwax(**data)
                
                # Show completion
                self.update_progress(100)
                
                messagebox.showinfo("Success", 
                                  "NHS Earwax Pathway form completed successfully!")
            
            elif pathway == 'itchyskin':
                messagebox.showinfo("Process Starting", 
                                  "Starting NHS Itchy Skin Pathway automation.\n"
                                  "Please do not close the browser window.")
                
                # Run automation (spinner animates during execution)
                run_itchyskin(**data)
                
                # Show completion
                self.update_progress(100)
                
                messagebox.showinfo("Success", 
                                  "NHS Itchy Skin Pathway form completed successfully!")
            
            elif pathway == 'constipation':
                messagebox.showinfo("Process Starting", 
                                  "Starting NHS Constipation Pathway automation.\n"
                                  "Please do not close the browser window.")
                
                # Run automation (spinner animates during execution)
                run_constipation(**data)
                
                # Show completion
                self.update_progress(100)
                
                messagebox.showinfo("Success", 
                                  "NHS Constipation Pathway form completed successfully!")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during automation:\n{str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = EmergencyPrescriptionGUI(root)
    root.mainloop()
