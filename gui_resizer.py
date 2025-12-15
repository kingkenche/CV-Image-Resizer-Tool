"""
Graphical User Interface for Image Resizer Tool
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import os
from image_resizer import ImageResizer


class ImageResizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Resizer Tool")
        self.root.geometry("750x750")
        self.root.resizable(True, True)
        self.root.minsize(700, 650)
        
        self.resizer = ImageResizer()
        self.input_path = None
        self.output_path = None
        self.preview_image = None
        
        self.setup_ui()
    
    def setup_ui(self):
        # Create main canvas with scrollbar
        main_canvas = tk.Canvas(self.root)
        scrollbar = tk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        scrollable_frame = tk.Frame(main_canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        main_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Use scrollable_frame as the parent for all widgets
        container = scrollable_frame
        
        # Title
        title_label = tk.Label(
            container, 
            text="Image Resizer Tool", 
            font=("Arial", 18, "bold"),
            pady=10
        )
        title_label.pack()
        
        # Input Section
        input_frame = tk.LabelFrame(container, text="Input Image", padx=10, pady=10)
        input_frame.pack(padx=20, pady=10, fill="x")
        
        self.input_label = tk.Label(input_frame, text="No file selected", fg="gray")
        self.input_label.pack(side="left", padx=5)
        
        tk.Button(
            input_frame, 
            text="Browse", 
            command=self.browse_input,
            width=10
        ).pack(side="right", padx=5)
        
        # Image Info Section
        info_frame = tk.LabelFrame(container, text="Image Information", padx=10, pady=10)
        info_frame.pack(padx=20, pady=10, fill="x")
        
        self.info_text = tk.Label(
            info_frame, 
            text="Load an image to see details", 
            justify="left",
            fg="gray"
        )
        self.info_text.pack(anchor="w")
        
        # Resize Options Section
        options_frame = tk.LabelFrame(container, text="Resize Options", padx=10, pady=10)
        options_frame.pack(padx=20, pady=10, fill="x")
        
        # Mode selection
        self.resize_mode = tk.StringVar(value="scale")
        
        tk.Radiobutton(
            options_frame, 
            text="Scale by percentage", 
            variable=self.resize_mode,
            value="scale",
            command=self.update_input_fields
        ).grid(row=0, column=0, sticky="w", pady=5)
        
        tk.Radiobutton(
            options_frame, 
            text="Set width (maintain aspect ratio)", 
            variable=self.resize_mode,
            value="width",
            command=self.update_input_fields
        ).grid(row=1, column=0, sticky="w", pady=5)
        
        tk.Radiobutton(
            options_frame, 
            text="Set height (maintain aspect ratio)", 
            variable=self.resize_mode,
            value="height",
            command=self.update_input_fields
        ).grid(row=2, column=0, sticky="w", pady=5)
        
        tk.Radiobutton(
            options_frame, 
            text="Set both width and height", 
            variable=self.resize_mode,
            value="both",
            command=self.update_input_fields
        ).grid(row=3, column=0, sticky="w", pady=5)
        
        # Input fields
        input_fields_frame = tk.Frame(options_frame)
        input_fields_frame.grid(row=4, column=0, sticky="ew", pady=10)
        
        # Scale percentage
        self.scale_frame = tk.Frame(input_fields_frame)
        tk.Label(self.scale_frame, text="Scale %:").pack(side="left", padx=5)
        self.scale_entry = tk.Entry(self.scale_frame, width=10)
        self.scale_entry.insert(0, "50")
        self.scale_entry.pack(side="left", padx=5)
        
        # Width
        self.width_frame = tk.Frame(input_fields_frame)
        tk.Label(self.width_frame, text="Width (px):").pack(side="left", padx=5)
        self.width_entry = tk.Entry(self.width_frame, width=10)
        self.width_entry.insert(0, "800")
        self.width_entry.pack(side="left", padx=5)
        
        # Height
        self.height_frame = tk.Frame(input_fields_frame)
        tk.Label(self.height_frame, text="Height (px):").pack(side="left", padx=5)
        self.height_entry = tk.Entry(self.height_frame, width=10)
        self.height_entry.insert(0, "600")
        self.height_entry.pack(side="left", padx=5)
        
        # Quality slider
        quality_frame = tk.Frame(options_frame)
        quality_frame.grid(row=5, column=0, sticky="ew", pady=10)
        tk.Label(quality_frame, text="JPEG Quality:").pack(side="left", padx=5)
        self.quality_var = tk.IntVar(value=95)
        self.quality_slider = tk.Scale(
            quality_frame, 
            from_=1, 
            to=100, 
            orient="horizontal",
            variable=self.quality_var,
            length=200
        )
        self.quality_slider.pack(side="left", padx=5)
        self.quality_label = tk.Label(quality_frame, text="95")
        self.quality_label.pack(side="left", padx=5)
        self.quality_var.trace("w", self.update_quality_label)
        
        self.update_input_fields()
        
        # Output Section
        output_frame = tk.LabelFrame(container, text="Output Location", padx=10, pady=10)
        output_frame.pack(padx=20, pady=10, fill="x")
        
        output_label_frame = tk.Frame(output_frame)
        output_label_frame.pack(side="left", fill="x", expand=True)
        
        self.output_label = tk.Label(
            output_label_frame, 
            text="Will be set automatically (same folder as input)", 
            fg="gray",
            wraplength=450,
            justify="left"
        )
        self.output_label.pack(anchor="w", padx=5)
        
        tk.Button(
            output_frame, 
            text="Change", 
            command=self.browse_output,
            width=10
        ).pack(side="right", padx=5)
        
        # Action Buttons
        button_frame = tk.Frame(container)
        button_frame.pack(padx=20, pady=20)
        
        tk.Button(
            button_frame,
            text="Resize Image",
            command=self.resize_image,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            width=15,
            height=2
        ).pack(side="left", padx=10)
        
        tk.Button(
            button_frame,
            text="Batch Resize Folder",
            command=self.batch_resize,
            bg="#2196F3",
            fg="white",
            font=("Arial", 12, "bold"),
            width=18,
            height=2
        ).pack(side="left", padx=10)
    
    def update_input_fields(self):
        """Show/hide input fields based on resize mode"""
        # Hide all first
        self.scale_frame.pack_forget()
        self.width_frame.pack_forget()
        self.height_frame.pack_forget()
        
        # Show relevant fields
        mode = self.resize_mode.get()
        if mode == "scale":
            self.scale_frame.pack(pady=5)
        elif mode == "width":
            self.width_frame.pack(pady=5)
        elif mode == "height":
            self.height_frame.pack(pady=5)
        elif mode == "both":
            self.width_frame.pack(pady=5)
            self.height_frame.pack(pady=5)
    
    def update_quality_label(self, *args):
        """Update quality label when slider moves"""
        self.quality_label.config(text=str(self.quality_var.get()))
    
    def browse_input(self):
        """Browse for input image"""
        filename = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp"),
                ("All files", "*.*")
            ]
        )
        
        if filename:
            self.input_path = filename
            self.input_label.config(text=os.path.basename(filename), fg="black")
            
            # Auto-set output path
            base, ext = os.path.splitext(filename)
            self.output_path = f"{base}_resized{ext}"
            # Show the full path so user knows where it will be saved
            display_path = self.output_path if len(self.output_path) < 60 else "..." + self.output_path[-57:]
            self.output_label.config(text=display_path, fg="black")
            
            # Show image info
            info = self.resizer.get_image_info(filename)
            if info:
                info_text = f"Format: {info['format']}\n"
                info_text += f"Mode: {info['mode']}\n"
                info_text += f"Size: {info['width']} x {info['height']} pixels"
                self.info_text.config(text=info_text, fg="black")
    
    def browse_output(self):
        """Browse for output path"""
        filename = filedialog.asksaveasfilename(
            title="Save resized image as",
            defaultextension=".jpg",
            filetypes=[
                ("JPEG", "*.jpg"),
                ("PNG", "*.png"),
                ("BMP", "*.bmp"),
                ("All files", "*.*")
            ]
        )
        
        if filename:
            self.output_path = filename
            # Show the full path so user knows where it will be saved
            display_path = filename if len(filename) < 60 else "..." + filename[-57:]
            self.output_label.config(text=display_path, fg="black")
    
    def resize_image(self):
        """Resize the selected image"""
        if not self.input_path:
            messagebox.showerror("Error", "Please select an input image")
            return
        
        if not self.output_path:
            messagebox.showerror("Error", "Please select an output path")
            return
        
        # Get resize parameters
        mode = self.resize_mode.get()
        width = None
        height = None
        scale = None
        
        try:
            if mode == "scale":
                scale = float(self.scale_entry.get())
            elif mode == "width":
                width = int(self.width_entry.get())
            elif mode == "height":
                height = int(self.height_entry.get())
            elif mode == "both":
                width = int(self.width_entry.get())
                height = int(self.height_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")
            return
        
        # Perform resize
        success = self.resizer.resize_image(
            self.input_path,
            self.output_path,
            width=width,
            height=height,
            scale_percent=scale,
            maintain_aspect_ratio=(mode != "both"),
            quality=self.quality_var.get()
        )
        
        if success:
            # Verify the file was actually created
            if os.path.exists(self.output_path):
                op = self.resizer.last_operation
                file_size = os.path.getsize(self.output_path) / 1024  # KB
                output_dir = os.path.dirname(os.path.abspath(self.output_path))
                
                message = "Image resized successfully!\n\n"
                if op is not None:
                    message += f"Original: {op['original_size'][0]} x {op['original_size'][1]}\n"
                    message += f"New: {op['new_size'][0]} x {op['new_size'][1]}\n"
                message += f"File size: {file_size:.1f} KB\n\n"
                message += f"Saved to:\n{self.output_path}\n\n"
                message += f"Folder: {output_dir}"
                
                result = messagebox.askquestion(
                    "Success",
                    message + "\n\nOpen folder?",
                    icon='info'
                )
                
                if result == 'yes':
                    self.open_folder(output_dir)
            else:
                messagebox.showerror("Error", f"Resize reported success but file not found at:\n{self.output_path}")
        else:
            messagebox.showerror("Error", "Failed to resize image. Check console for details.")
    
    def open_folder(self, folder_path):
        """Open folder in file explorer"""
        import subprocess
        import platform
        
        try:
            if platform.system() == 'Windows':
                os.startfile(folder_path)
            elif platform.system() == 'Darwin':  # macOS
                subprocess.run(['open', folder_path])
            else:  # Linux
                subprocess.run(['xdg-open', folder_path])
        except Exception as e:
            messagebox.showerror("Error", f"Could not open folder:\n{e}")
    
    def batch_resize(self):
        """Batch resize all images in a folder"""
        input_folder = filedialog.askdirectory(title="Select input folder")
        if not input_folder:
            return
        
        output_folder = filedialog.askdirectory(title="Select output folder")
        if not output_folder:
            return
        
        # Get resize parameters
        mode = self.resize_mode.get()
        width = None
        height = None
        scale = None
        
        try:
            if mode == "scale":
                scale = float(self.scale_entry.get())
            elif mode == "width":
                width = int(self.width_entry.get())
            elif mode == "height":
                height = int(self.height_entry.get())
            elif mode == "both":
                width = int(self.width_entry.get())
                height = int(self.height_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric values")
            return
        
        # Perform batch resize
        results = self.resizer.batch_resize(
            input_folder,
            output_folder,
            width=width,
            height=height,
            scale_percent=scale,
            maintain_aspect_ratio=(mode != "both"),
            quality=self.quality_var.get()
        )
        
        message = f"Batch resize completed!\n\n"
        message += f"Success: {results['success']}\n"
        message += f"Failed: {results['failed']}\n\n"
        message += f"Output folder:\n{output_folder}"
        
        if results['success'] > 0:
            result = messagebox.askquestion(
                "Batch Resize Complete",
                message + "\n\nOpen output folder?",
                icon='info'
            )
            if result == 'yes':
                self.open_folder(output_folder)
        else:
            messagebox.showwarning("Batch Resize", message)


def main():
    root = tk.Tk()
    app = ImageResizerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
