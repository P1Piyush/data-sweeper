import sys
import argparse
import pandas as pd
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

console = Console()

def clean_data(file_path):
    """Reads, cleans, and standardizes a CSV or Excel file."""
    try:
        # Load the data
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith('.xlsx') or file_path.endswith('.xls'):
            df = pd.read_excel(file_path)
        else:
            console.print("[red]Error:[/] Unsupported file format. Please provide a CSV or Excel file.")
            sys.exit(1)
            
        initial_shape = df.shape
        
        # 1. Clean Column Names
        df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace(r'[^\w\s]', '', regex=True)
        
        # 2. Drop completely empty rows and columns
        df.dropna(how='all', inplace=True)
        df.dropna(axis=1, how='all', inplace=True)
        
        # 3. Fill missing values (Basic strategy: fill numeric with median, object with 'Unknown')
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col].fillna('Unknown', inplace=True)
            else:
                df[col].fillna(df[col].median(), inplace=True)
                
        # 4. Remove duplicates
        df.drop_duplicates(inplace=True)
        
        final_shape = df.shape
        
        # Save the cleaned file
        base, ext = file_path.rsplit('.', 1)
        output_path = f"{base}_cleaned.{ext}"
        
        if file_path.endswith('.csv'):
            df.to_csv(output_path, index=False)
        else:
            df.to_excel(output_path, index=False)
            
        return initial_shape, final_shape, output_path
        
    except Exception as e:
        console.print(f"[red]Failed to process {file_path}:[/] {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="DataSweeper - Automated CSV/Excel Cleaner")
    parser.add_argument("file", help="Path to the CSV or Excel file to clean")
    args = parser.parse_args()

    console.print(Panel("[bold green]🧹 DataSweeper[/]", box=box.DOUBLE_EDGE, expand=False))
    
    with console.status(f"[bold cyan]Cleaning {args.file}...", spinner="dots"):
        initial, final, output_path = clean_data(args.file)
        
    table = Table(box=box.SIMPLE)
    table.add_column("Metric", style="cyan")
    table.add_column("Value", justify="right", style="magenta")
    
    table.add_row("Rows Removed (Nulls/Dupes)", str(initial[0] - final[0]))
    table.add_row("Initial Shape", f"{initial[0]} rows, {initial[1]} cols")
    table.add_row("Final Shape", f"{final[0]} rows, {final[1]} cols")
    table.add_row("Saved To", output_path)
    
    console.print(table)
    console.print("[bold green]✨ Data successfully cleaned and standardized![/]")

if __name__ == "__main__":
    main()
