"""
Batch Image Resizer - GUI Application

A powerful, modern GUI tool for resizing entire folders of images
with preview functionality and real-time progress tracking.
"""

import os
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from typing import Optional

from PIL import Image, ImageTk

from batch_image_resizer import __version__
from batch_image_resizer.core.config import (
    ImageFormat,
    ProcessingConfig,
    ResamplingFilter,
    ResizeMode,
)
from batch_image_resizer.core.processor import ImageProcessor
from batch_image_resizer.utils.logging import configure_logging


class BatchImageResizerGUI:
    """Main GUI application for batch image resizing with modern UX."""

    def __init__(self, root: tk.Tk) -> None:
        """Initialize the GUI application.

        Args:
            root: The root Tkinter window
        """
        self.root = root
        self.root.title(f"Batch Image Resizer v{__version__}")
        self.root.geometry("950x800")
        self.root.resizable(True, True)

        # Variables
        self.input_folder = tk.StringVar()
        self.output_folder = tk.StringVar()
        self.width_var = tk.StringVar(value="")
        self.height_var = tk.StringVar(value="")
        self.quality_var = tk.IntVar(value=95)
        self.format_var = tk.StringVar(value="JPEG")
        self.mode_var = tk.StringVar(value="fit")
        self.filter_var = tk.StringVar(value="lanczos")
        self.maintain_aspect = tk.BooleanVar(value=True)
        self.optimize_var = tk.BooleanVar(value=True)
        self.preserve_metadata_var = tk.BooleanVar(value=False)

        self.preview_image: Optional[Image.Image] = None
        self.preview_photo: Optional[ImageTk.PhotoImage] = None
        self.processor = ImageProcessor()

        # Configure logging
        configure_logging(level="INFO")

        # Setup UI
        self._setup_ui()

    def _setup_ui(self) -> None:
        """Setup the user interface."""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Title
        title_label = ttk.Label(
            main_frame,
            text=f"Batch Image Resizer v{__version__}",
            font=("Arial", 18, "bold"),
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 15))

        # Sections
        row = 1
        row = self._create_folder_section(main_frame, row)
        row = self._create_settings_section(main_frame, row)
        row = self._create_advanced_section(main_frame, row)
        row = self._create_preview_section(main_frame, row)
        row = self._create_progress_section(main_frame, row)
        row = self._create_action_buttons(main_frame, row)

        # Configure grid weights
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(4, weight=1)  # Preview section expands

    def _create_folder_section(self, parent: ttk.Frame, row: int) -> int:
        """Create folder selection section."""
        folder_frame = ttk.LabelFrame(parent, text="📁 Folders", padding="10")
        folder_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        folder_frame.columnconfigure(1, weight=1)

        # Input folder
        ttk.Label(folder_frame, text="Input Folder:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(folder_frame, textvariable=self.input_folder).grid(
            row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5
        )
        ttk.Button(folder_frame, text="Browse...", command=self._browse_input).grid(
            row=0, column=2, pady=5
        )

        # Output folder
        ttk.Label(folder_frame, text="Output Folder:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(folder_frame, textvariable=self.output_folder).grid(
            row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5
        )
        ttk.Button(folder_frame, text="Browse...", command=self._browse_output).grid(
            row=1, column=2, pady=5
        )

        return row + 1

    def _create_settings_section(self, parent: ttk.Frame, row: int) -> int:
        """Create settings section."""
        settings_frame = ttk.LabelFrame(parent, text="⚙️ Resize Settings", padding="10")
        settings_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        settings_frame.columnconfigure(1, weight=1)
        settings_frame.columnconfigure(3, weight=1)

        # Dimensions
        ttk.Label(settings_frame, text="Width (px):").grid(row=0, column=0, sticky=tk.W, pady=5)
        width_entry = ttk.Entry(settings_frame, textvariable=self.width_var, width=15)
        width_entry.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)

        ttk.Label(settings_frame, text="Height (px):").grid(
            row=0, column=2, sticky=tk.W, padx=(20, 0), pady=5
        )
        height_entry = ttk.Entry(settings_frame, textvariable=self.height_var, width=15)
        height_entry.grid(row=0, column=3, sticky=tk.W, padx=5, pady=5)

        # Mode and Format
        ttk.Label(settings_frame, text="Resize Mode:").grid(row=1, column=0, sticky=tk.W, pady=5)
        mode_combo = ttk.Combobox(
            settings_frame,
            textvariable=self.mode_var,
            values=["fit", "fill", "exact", "scale"],
            state="readonly",
            width=12,
        )
        mode_combo.grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)

        ttk.Label(settings_frame, text="Output Format:").grid(
            row=1, column=2, sticky=tk.W, padx=(20, 0), pady=5
        )
        format_combo = ttk.Combobox(
            settings_frame,
            textvariable=self.format_var,
            values=["JPEG", "PNG", "WEBP", "BMP", "TIFF", "GIF"],
            state="readonly",
            width=12,
        )
        format_combo.grid(row=1, column=3, sticky=tk.W, padx=5, pady=5)

        # Quality slider
        ttk.Label(settings_frame, text="Quality:").grid(row=2, column=0, sticky=tk.W, pady=5)
        quality_frame = ttk.Frame(settings_frame)
        quality_frame.grid(row=2, column=1, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        quality_slider = ttk.Scale(
            quality_frame, from_=1, to=100, orient=tk.HORIZONTAL, variable=self.quality_var
        )
        quality_slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

        self.quality_label = ttk.Label(quality_frame, text="95")
        self.quality_label.pack(side=tk.LEFT)

        quality_slider.configure(command=self._update_quality_label)

        return row + 1

    def _create_advanced_section(self, parent: ttk.Frame, row: int) -> int:
        """Create advanced settings section."""
        advanced_frame = ttk.LabelFrame(parent, text="🔧 Advanced Options", padding="10")
        advanced_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        # Checkboxes
        ttk.Checkbutton(
            advanced_frame, text="Maintain Aspect Ratio", variable=self.maintain_aspect
        ).grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)

        ttk.Checkbutton(advanced_frame, text="Optimize Output", variable=self.optimize_var).grid(
            row=0, column=1, sticky=tk.W, padx=5, pady=2
        )

        ttk.Checkbutton(
            advanced_frame, text="Preserve EXIF Metadata", variable=self.preserve_metadata_var
        ).grid(row=0, column=2, sticky=tk.W, padx=5, pady=2)

        # Resampling filter
        ttk.Label(advanced_frame, text="Resampling Filter:").grid(
            row=1, column=0, sticky=tk.W, padx=5, pady=5
        )
        filter_combo = ttk.Combobox(
            advanced_frame,
            textvariable=self.filter_var,
            values=["lanczos", "bicubic", "bilinear", "nearest"],
            state="readonly",
            width=15,
        )
        filter_combo.grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)

        return row + 1

    def _create_preview_section(self, parent: ttk.Frame, row: int) -> int:
        """Create preview section."""
        preview_frame = ttk.LabelFrame(parent, text="👁️ Preview", padding="10")
        preview_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(1, weight=1)

        # Preview button
        ttk.Button(preview_frame, text="Preview First Image", command=self._preview_image).grid(
            row=0, column=0, pady=(0, 10)
        )

        # Preview canvas
        self.preview_canvas = tk.Canvas(
            preview_frame, bg="#f0f0f0", height=280, relief=tk.SUNKEN, borderwidth=2
        )
        self.preview_canvas.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Preview info label
        self.preview_info = ttk.Label(preview_frame, text="No preview loaded")
        self.preview_info.grid(row=2, column=0, pady=(10, 0))

        return row + 1

    def _create_progress_section(self, parent: ttk.Frame, row: int) -> int:
        """Create progress section."""
        progress_frame = ttk.LabelFrame(parent, text="📊 Progress", padding="10")
        progress_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        progress_frame.columnconfigure(0, weight=1)

        # Progress bar
        self.progress_bar = ttk.Progressbar(progress_frame, mode="determinate", length=300)
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)

        # Status label
        self.status_label = ttk.Label(progress_frame, text="Ready")
        self.status_label.grid(row=1, column=0, sticky=tk.W)

        return row + 1

    def _create_action_buttons(self, parent: ttk.Frame, row: int) -> int:
        """Create action buttons."""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=row, column=0, columnspan=3, pady=10)

        self.start_button = ttk.Button(
            button_frame, text="▶ Start Batch Resize", command=self._start_batch_resize
        )
        self.start_button.pack(side=tk.LEFT, padx=5)

        ttk.Button(button_frame, text="🗑️ Clear", command=self._clear_form).pack(
            side=tk.LEFT, padx=5
        )

        return row + 1

    def _browse_input(self) -> None:
        """Browse for input folder."""
        folder = filedialog.askdirectory(title="Select Input Folder")
        if folder:
            self.input_folder.set(folder)
            # Auto-suggest output folder
            if not self.output_folder.get():
                suggested = os.path.join(folder, "resized")
                self.output_folder.set(suggested)

    def _browse_output(self) -> None:
        """Browse for output folder."""
        folder = filedialog.askdirectory(title="Select Output Folder")
        if folder:
            self.output_folder.set(folder)

    def _update_quality_label(self, value: str) -> None:
        """Update quality label with slider value."""
        self.quality_label.config(text=str(int(float(value))))

    def _preview_image(self) -> None:
        """Preview the first image with current settings."""
        input_folder = self.input_folder.get()
        if not input_folder or not os.path.exists(input_folder):
            messagebox.showerror("Error", "Please select a valid input folder first.")
            return

        # Find first image in folder
        first_image = None
        for root, _, files in os.walk(input_folder):
            for file in files:
                file_path = Path(root) / file
                if self.processor.is_supported_image(file_path):
                    first_image = file_path
                    break
            if first_image:
                break

        if not first_image:
            messagebox.showwarning("No Images", "No supported images found in the selected folder.")
            return

        try:
            # Get configuration
            config = self._build_config()

            # Load and resize image
            with Image.open(first_image) as img:
                original_size = img.size

                # Calculate new size
                if config.width or config.height:
                    new_size = self.processor.calculate_new_dimensions(img.size, config)
                else:
                    new_size = img.size

                # Create resized preview
                resized = img.resize(new_size, Image.Resampling.LANCZOS)

                # Scale down for display if needed
                display_size = self._scale_for_display(new_size, 800, 240)
                display_image = resized.resize(display_size, Image.Resampling.LANCZOS)

                # Convert to PhotoImage
                self.preview_photo = ImageTk.PhotoImage(display_image)

                # Display on canvas
                self.preview_canvas.delete("all")
                canvas_width = self.preview_canvas.winfo_width()
                canvas_height = self.preview_canvas.winfo_height()
                x = (canvas_width - display_size[0]) // 2 if canvas_width > 1 else 10
                y = (canvas_height - display_size[1]) // 2 if canvas_height > 1 else 10
                self.preview_canvas.create_image(x, y, anchor=tk.NW, image=self.preview_photo)

                # Update info
                info_text = (
                    f"Original: {original_size[0]}x{original_size[1]} → "
                    f"Resized: {new_size[0]}x{new_size[1]} | "
                    f"File: {first_image.name}"
                )
                self.preview_info.config(text=info_text)

        except ValueError as e:
            messagebox.showerror("Error", f"Invalid configuration: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to preview image: {str(e)}")

    def _scale_for_display(self, size: tuple, max_width: int, max_height: int) -> tuple:
        """Scale image to fit display area."""
        width, height = size
        ratio = min(max_width / width, max_height / height, 1.0)
        return (int(width * ratio), int(height * ratio))

    def _build_config(self) -> ProcessingConfig:
        """Build processing configuration from GUI values."""
        width = int(self.width_var.get()) if self.width_var.get() else None
        height = int(self.height_var.get()) if self.height_var.get() else None

        return ProcessingConfig(
            width=width,
            height=height,
            quality=self.quality_var.get(),
            output_format=ImageFormat(self.format_var.get()),
            resize_mode=ResizeMode(self.mode_var.get()),
            resampling_filter=ResamplingFilter(self.filter_var.get()),
            maintain_aspect=self.maintain_aspect.get(),
            optimize=self.optimize_var.get(),
            preserve_metadata=self.preserve_metadata_var.get(),
        )

    def _start_batch_resize(self) -> None:
        """Start batch resizing in a separate thread."""
        # Validate inputs
        if not self.input_folder.get():
            messagebox.showerror("Error", "Please select an input folder.")
            return

        if not self.output_folder.get():
            messagebox.showerror("Error", "Please select an output folder.")
            return

        if not os.path.exists(self.input_folder.get()):
            messagebox.showerror("Error", "Input folder does not exist.")
            return

        # Build configuration
        try:
            config = self._build_config()
            config.validate_config()
        except ValueError as e:
            messagebox.showerror("Configuration Error", str(e))
            return

        # Disable start button during processing
        self.start_button.config(state="disabled")

        # Start processing in background thread
        thread = threading.Thread(
            target=self._batch_resize_worker, args=(config,), daemon=True
        )
        thread.start()

    def _batch_resize_worker(self, config: ProcessingConfig) -> None:
        """Worker thread for batch resizing."""
        try:

            def progress_callback(current: int, total: int, filename: str) -> None:
                # Update progress bar and status
                progress = (current / total) * 100
                self.root.after(0, lambda: self.progress_bar.config(value=progress))
                self.root.after(
                    0,
                    lambda: self.status_label.config(text=f"Processing {current}/{total}: {filename}"),
                )

            # Perform batch resize
            result = self.processor.batch_resize(
                Path(self.input_folder.get()),
                Path(self.output_folder.get()),
                config,
                progress_callback,
            )

            # Show completion message
            self.root.after(
                0,
                lambda: messagebox.showinfo(
                    "Complete",
                    f"Successfully resized {result.successful} out of {result.total} images.\n"
                    f"Success Rate: {result.success_rate:.1f}%\n"
                    f"Output saved to: {self.output_folder.get()}",
                ),
            )

            # Reset progress
            self.root.after(0, lambda: self.progress_bar.config(value=0))
            self.root.after(0, lambda: self.status_label.config(text="Ready"))

        except Exception as e:
            self.root.after(
                0, lambda: messagebox.showerror("Error", f"Batch resize failed: {str(e)}")
            )
            self.root.after(0, lambda: self.status_label.config(text="Error occurred"))

        finally:
            # Re-enable start button
            self.root.after(0, lambda: self.start_button.config(state="normal"))

    def _clear_form(self) -> None:
        """Clear all form fields."""
        self.input_folder.set("")
        self.output_folder.set("")
        self.width_var.set("")
        self.height_var.set("")
        self.quality_var.set(95)
        self.format_var.set("JPEG")
        self.mode_var.set("fit")
        self.filter_var.set("lanczos")
        self.maintain_aspect.set(True)
        self.optimize_var.set(True)
        self.preserve_metadata_var.set(False)
        self.progress_bar.config(value=0)
        self.status_label.config(text="Ready")
        self.preview_canvas.delete("all")
        self.preview_info.config(text="No preview loaded")


def main() -> None:
    """Main entry point for the GUI application."""
    root = tk.Tk()

    # Set style
    style = ttk.Style()
    style.theme_use("clam")

    # Create and run application
    app = BatchImageResizerGUI(root)

    # Center window
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")

    root.mainloop()


if __name__ == "__main__":
    main()
