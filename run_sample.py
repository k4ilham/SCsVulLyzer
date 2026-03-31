import subprocess
import os
import sys
import pandas as pd

vulnerable_dir = r"c:\bccc\SCsVulLyzer\Vulnerable_SourceCodes"
secure_dir = r"c:\bccc\SCsVulLyzer\Secure_SourceCodes"
tool_path = r"c:\bccc\SCsVulLyzer\SCsVulLyzer-V2.0\main.py"

def check_requirements():
    req_path = os.path.join(os.path.dirname(tool_path), "requirements.txt")
    if os.path.exists(req_path):
        print("Memeriksa dan menginstall dependensi PIP dari requirements.txt...")
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", req_path, "--quiet"], check=True)
            print("Semua dependensi terinstall dengan baik!")
        except subprocess.CalledProcessError as e:
            print("Gagal menginstall dependensi. Pastikan PIP berjalan dengan benar.")
            sys.exit(1)

def run_analysis(directory, label, max_files=10):
    print(f"\n--- Analyzing {label} Contracts (Testing {max_files} files) ---")
    all_results = []
    
    if not os.path.exists(directory):
        print(f"Directory tidak ditemukan: {directory}")
        return all_results
        
    files = [f for f in os.listdir(directory) if f.endswith('.sol')]
    
    # Batasi jumlah file hanya 10 data
    files = files[:max_files]
    total_files = len(files)
    
    if total_files == 0:
        print(f"Tidak ada file .sol ditemukan di {directory}")
        return all_results
        
    for index, f in enumerate(files, start=1):
        file_path = os.path.join(directory, f)
        print(f"[{index}/{total_files}] Analyzing {label}: {f}")
        try:
            result = subprocess.run(["python", tool_path, file_path], capture_output=True, text=True, check=True)
            
            # Parse output lines into a dictionary
            # Konversi filename (menghapus ekstensinya) menjadi hash_id dan ubah label string menjadi angka biner 1 / 0
            hash_id = os.path.splitext(f)[0]
            numeric_label = 1 if label == "Vulnerable" else 0
            features = {"hash_id": hash_id, "label": numeric_label}
            for line in result.stdout.strip().split('\n'):
                if ': ' in line:
                    parts = line.split(': ', 1)
                    if len(parts) == 2:
                        key, value = parts
                        # Try to convert value to number if possible
                        try:
                            if '.' in value:
                                features[key] = float(value)
                            else:
                                features[key] = int(value)
                        except ValueError:
                            features[key] = value
            
            all_results.append(features)
        except subprocess.CalledProcessError as e:
            print(f"Error analyzing {f}: {e.stderr}")
            
    return all_results

# Check pip dependencies first
# check_requirements()

# Menjalankan untuk dataset Vulnerable (Maksimal 10 data)
vulnerable_results = run_analysis(vulnerable_dir, "Vulnerable", max_files=10)

# Menjalankan untuk dataset Secure (Maksimal 10 data)
secure_results = run_analysis(secure_dir, "Secure", max_files=10)

# Simpan ke file BCCC-VolSCs-2023_Vulnerable.csv
if vulnerable_results:
    df_vuln = pd.DataFrame(vulnerable_results)
    output_vuln_csv = "Sample_BCCC-VolSCs-2023_Vulnerable.csv"
    # Menyesuaikan index mulai dari 1 dan disimpan seperti pada gambar
    df_vuln.index = range(1, len(df_vuln) + 1)
    df_vuln.to_csv(output_vuln_csv, index=True)
    print(f"\nHasil Vulnerable telah disimpan ke: {os.path.abspath(output_vuln_csv)}")
    print(f"Total baris: {len(df_vuln)}")
else:
    print("\nTidak ada data Vulnerable untuk disimpan.")

# Simpan ke file BCCC-VolSCs-2023_Secure.csv
if secure_results:
    df_secure = pd.DataFrame(secure_results)
    output_secure_csv = "Sample_BCCC-VolSCs-2023_Secure.csv"
    # Menyesuaikan index mulai dari 1 dan disimpan seperti pada gambar
    df_secure.index = range(1, len(df_secure) + 1)
    df_secure.to_csv(output_secure_csv, index=True)
    print(f"\nHasil Secure telah disimpan ke: {os.path.abspath(output_secure_csv)}")
    print(f"Total baris: {len(df_secure)}")
else:
    print("\nTidak ada data Secure untuk disimpan.")
