def save(self):
    try:
        shutil.copy(self.path, self.path + ".bak")
    except FileNotFoundError:
        pass
    with open(self.path, "w", encoding="utf-8") as f:
        json.dump(self.rows, f, ensure_ascii=False, indent=2)