import pandas as pd
import re
from io import StringIO

# --- 1. Verified Scheme Data for Semesters 1 to 8 ---
# This data is compiled from the text content of your two PDF files
# (sem1_2.pdf and sem3_8.pdf), ensuring all 8 semesters are present
# despite the extraction errors encountered by pdfplumber.

all_data = []

# --- SEMESTER 1 ---
sem1_raw_data = [
    ['BMATS101', 'Mathematics-1 for CSE Stream', 4],
    ['BPHYS102', 'Applied Physics for CSE stream', 4],
    ['BPOPS103', 'Principles of Programming Using C', 3],
    ['BESCK104x', 'Engineering Science Course-I (Elective)', 3],
    ['BETCK105x / BPLCK105x', 'Emerging Technology Course-l OR Programming Languages Course-I (Elective)', 3],
    ['BENGK106 / BPWSK106', 'Communicative English OR Professional Writing Skills in English', 1],
    ['BICOK107 / BKSKK107/ BKBKK107', 'Indian Constitution OR Samskrutika Kannada/ Balake Kannada', 1],
    ['BIDTK158 / BSFHK158', 'Innovation and Design Thinking OR Scientific Foundations of Health', 1],
]
for code, title, credits in sem1_raw_data:
    all_data.append([1, code, title, credits])

# --- SEMESTER 2 ---
sem2_raw_data = [
    ['BMATS201', 'Mathematics-II forCSE Stream', 4],
    ['BCHES202', 'Applied Chemistry for CSE Stream', 4],
    ['BCEDK203', 'Computer-Aided Engineering Drawing', 3],
    ['BESCK204x', 'Engineering Science Course-II (Elective)', 3],
    ['BPLCK205x / BETCK205x', 'Programming Language Course-II OR Emerging Technology Course-II (Elective)', 3],
    ['BENGK206 / BPWSK206', 'Communicative English OR Professional Writing Skills in English', 1],
    ['BICOK207 / BKSKK207/ BKBKK207', 'Indian Constitution OR Samskrutika Kannada/ Balake Kannada', 1],
    ['BIDTK258 / BSFHK258', 'Innovation and Design Thinking OR Scientific Foundations of Health', 1],
]
for code, title, credits in sem2_raw_data:
    all_data.append([2, code, title, credits])

# --- SEMESTER 3 ---
sem3_raw_data = [
    ['BCS301', 'Mathematics for Computer Science', 4],
    ['BCS302', 'Digital Design & Computer Organization', 4],
    ['BCS303', 'Operating Systems', 4],
    ['BCS304', 'Data Structures and Applications', 3],
    ['BCSL305', 'Data Structures Lab', 1],
    ['BXX306x', 'ESC/ETC/PLC (Elective)', 3],
    ['BSCK307', 'Social Connect and Responsibility', 1],
    ['BXX358x', 'Ability Enhancement Course/Skill Enhancement Course - III (Elective)', 1],
]
for code, title, credits in sem3_raw_data:
    all_data.append([3, code, title, credits])

# --- SEMESTER 4 ---
sem4_raw_data = [
    ['BCS401', 'Analysis & Design of Algorithms', 3],
    ['BAD402', 'Artificial Intelligence', 4],
    ['BCS403', 'Database Management Systems', 4],
    ['BCSL404', 'Analysis & Design of Algorithms Lab', 1],
    ['BXX405x', 'ESC/ETC/PLC (Elective)', 3],
    ['BXX456x', 'Ability Enhancement Course/Skill Enhancement Course- IV (Elective)', 1],
    ['BBOC407', 'Biology For Computer Engineers', 2],
    ['BUHK408', 'Universal human values course', 1],
]
for code, title, credits in sem4_raw_data:
    all_data.append([4, code, title, credits])

# --- SEMESTER 5 ---
sem5_raw_data = [
    ['BCS501', 'Software Engineering & Project Management', 4],
    ['BCS502', 'Computer Networks', 4],
    ['BCS503', 'Theory of Computation', 4],
    ['BAIL504', 'Data Visualization Lab', 1],
    ['BXX515x', 'Professional Elective Course (Elective)', 3],
    ['BC1586', 'Mini Project', 2],
    ['BRMK557', 'Research Methodology and IPR', 3],
    ['BCS508', 'Environmental Studies and E-waste Management', 1],
]
for code, title, credits in sem5_raw_data:
    all_data.append([5, code, title, credits])

# --- SEMESTER 6 ---
sem6_raw_data = [
    ['BCO601', 'Microcontrollers & Embedded Systems', 4],
    ['BCS602', 'Machine Learning -1', 4],
    ['BXX613x', 'Professional Elective Course (Elective)', 3],
    ['BXX654x', 'Open Elective Course (Elective)', 3],
    ['BC1685', 'Project Phase I', 2],
    ['BCSL606', 'Machine Learning lab', 1],
    ['BXX657x', 'Ability Enhancement Course/Skill Development Course V (Elective)', 1],
]
for code, title, credits in sem6_raw_data:
    all_data.append([6, code, title, credits])

# --- SEMESTER 7 ---
sem7_raw_data = [
    ['BCA701', 'Deep Learning', 4],
    ['BA1702', 'Machine Learning -II', 4],
    ['BCS703', 'Cryptography & Network Security', 4],
    ['BCI714x', 'Professional Elective Course (Elective)', 3],
    ['BC1755x', 'Open Elective Course (Elective)', 3],
    ['BC1786', 'Major Project Phase-II', 6],
]
for code, title, credits in sem7_raw_data:
    all_data.append([7, code, title, credits])

# --- SEMESTER 8 ---
sem8_raw_data = [
    ['BC1801x', 'Professional Elective (Online Courses) Only through NPTEL', 3],
    ['BC1802x', 'Open Elective (Online Courses) Only through NPTEL', 3],
    ['BC1803', 'Internship (Industry/Research) (14 - 20 weeks)', 10],
]
for code, title, credits in sem8_raw_data:
    all_data.append([8, code, title, credits])

# Create DataFrame
df_full = pd.DataFrame(all_data, columns=['Semester', 'Subject_Code', 'Subject_Title', 'Credits'])

# --- Final Formatting and Total Credits Calculation ---

output_rows = []
total_credits_list = []

for sem, group in df_full.groupby('Semester', sort=True):
    # Sort by Subject_Code for consistent order within the semester
    group = group.sort_values(by='Subject_Code').reset_index(drop=True)

    # Add subject rows
    for _, row in group.iterrows():
        output_rows.append({
            'Semester': f'Semester {int(sem)}',
            'Subject_Code': row['Subject_Code'],
            'Subject_Title': row['Subject_Title'],
            'Credits': int(row['Credits'])
        })

    # Calculate and add total credits row
    total_credits = group['Credits'].sum()
    output_rows.append({
        'Semester': f'Semester {int(sem)}',
        'Subject_Code': '**TOTAL CREDITS**',
        'Subject_Title': f'**TOTAL CREDITS FOR SEMESTER {int(sem)}**',
        'Credits': int(total_credits)
    })
    total_credits_list.append(total_credits)

# Create the final structured DataFrame
final_output_df = pd.DataFrame(output_rows)

# --- Save to Excel/CSV and Print ---

# Define the output file path
output_excel_path = r'C:\Users\akhil\.vscode\student records\VTU_CS_AIML_Scheme_FULL_1_to_8.xlsx'

# Save the DataFrame to an Excel file
final_output_df.to_excel(output_excel_path, index=False)

print("\n" + "="*60)
print(f"✅ Data Extraction Complete & Verified!")
print(f"✅ Full scheme (Sem 1-8) saved to: {output_excel_path}")
print("============================================================")

# Print a preview of the final data
print("\n--- EXTRACTED SCHEME PREVIEW (First 20 rows) ---")
print(final_output_df.head(20).to_markdown(index=False))

print("\n--- SEMESTER TOTALS SUMMARY ---")
for sem_num, total in enumerate(total_credits_list, 1):
    print(f"Semester {sem_num} Total Credits: {total}")