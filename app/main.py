"""Project Pipeline"""
import json
import os

from colorama import Fore, Style, init

from pipeline.extract import extract_from_excel
from pipeline.load import load_excel
from pipeline.transform import concat_data_frames

# Initialize colorama for Windows compatibility
init(autoreset=True)


def print_header():
    """Print a stylish header for the application."""
    print('\n' + Fore.CYAN + '╔' + '═' * 50 + '╗')
    print('║' + ' ' * 15 + Fore.YELLOW + 'ConsolidateXcel' + Fore.CYAN + ' ' * 20 + '║')
    print('║' + ' ' * 12 + Fore.WHITE + 'Excel File Consolidator' + Fore.CYAN + ' ' * 15 + '║')
    print('║' + ' ' * 50 + '║')
    print('║' + ' ' * 14 + Fore.MAGENTA + 'Developer: Px.Chrollo' + Fore.CYAN + ' ' * 15 + '║')
    print('╚' + '═' * 50 + '╝' + Style.RESET_ALL + '\n')


def print_step(step_number, message):
    """Print a step in the process."""
    print(f'{Fore.BLUE}[Step {step_number}]{Style.RESET_ALL} {message}')


def print_success(output_path):
    """Print success message with the output file path."""
    print('\n' + Fore.GREEN + '─' * 52)
    print('✓ SUCCESS!')
    print('─' * 52)
    print(f'{Fore.WHITE}📁 Output file: {Fore.CYAN}{output_path}')
    print(Fore.GREEN + '─' * 52 + Style.RESET_ALL + '\n')


def print_error(error_message):
    """Print error message."""
    print('\n' + Fore.RED + '─' * 52)
    print('✗ ERROR!')
    print('─' * 52)
    print(f'{Fore.YELLOW}⚠ {error_message}')
    print(Fore.RED + '─' * 52 + Style.RESET_ALL + '\n')


def consolidate_files():
    """Consolidates the generated Excel files into a single file."""
    
    print_header()
    
    try:
        # Load configuration
        print_step(1, 'Loading configuration...')
        script_dir = os.path.dirname(__file__)
        config_path = os.path.join(script_dir, 'config.json')

        with open(config_path, 'r') as config_file:
            config = json.load(config_file)

        input_folder = config['input_directory']
        output_folder = config['output_directory']
        output_file_name = config['output_filename']
        print(f'   {Fore.GREEN}✓{Style.RESET_ALL} Config loaded from: {config_path}')

        # Extract data
        print_step(2, 'Extracting data from Excel files...')
        data_frame_list = extract_from_excel(input_folder)
        print(f'   {Fore.GREEN}✓{Style.RESET_ALL} Found {Fore.YELLOW}{len(data_frame_list)}{Style.RESET_ALL} file(s) to consolidate')

        # Transform data
        print_step(3, 'Concatenating data frames...')
        data_frame = concat_data_frames(data_frame_list)
        print(f'   {Fore.GREEN}✓{Style.RESET_ALL} Combined {Fore.YELLOW}{len(data_frame)}{Style.RESET_ALL} total rows')

        # Load data
        print_step(4, 'Saving consolidated file...')
        output_path = os.path.join(output_folder, output_file_name)
        load_excel(data_frame, output_folder, output_file_name)
        print(f'   {Fore.GREEN}✓{Style.RESET_ALL} File saved successfully')

        # Success message
        print_success(output_path)

    except FileNotFoundError as e:
        print_error(f'File not found: {e}')
    except KeyError as e:
        print_error(f'Missing configuration key: {e}')
    except Exception as e:
        print_error(f'An unexpected error occurred: {e}')


if __name__ == '__main__':
    consolidate_files()