class Enricher:
    def __init__(self, passmark_scraper):
        self.pm = passmark_scraper

    def cpu_score(self, name):
        if not name:
            return 0.0

        score = self.pm.find_cpu_score(name)
        return float(score) if score is not None else 0.0

    def gpu_score(self, name):
        if not name:
            return 0.0

        score = self.pm.find_gpu_score(name)
        return float(score) if score is not None else 0.0