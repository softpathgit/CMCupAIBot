import sqlite3
import pandas as pd
import os
import glob

from bots.registry import get_bot_profile
from rag.bot_context import get_current_bot_id

_stores: dict[str, "DataStore"] = {}


class DataStore:
    """Per-bot in-memory SQLite loaded from that bot's CSV pack."""

    def __init__(self):
        self.conn = sqlite3.connect(":memory:", check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.initialized = False

    def init_db(self, csv_dir: str | None = None):
        if self.initialized:
            print("[OK] DataStore already initialized.")
            return

        if csv_dir is None:
            prof = get_bot_profile(get_current_bot_id())
            csv_dir = prof.csv_dir

        print(f"[*] Initializing SQLite Data Store from {csv_dir!r}...")

        csv_files = glob.glob(os.path.join(csv_dir, "*.csv"))
        for f in csv_files:
            try:
                table_name = os.path.splitext(os.path.basename(f))[0]
                # Fee table must load with numeric columns so spec SQL can sum in SQLite.
                if table_name == "re_tb_regular_fee_master":
                    df = pd.read_csv(f)
                else:
                    df = pd.read_csv(f, dtype=str)
                df.columns = df.columns.str.strip().str.lower()
                df.to_sql(table_name, self.conn, if_exists="replace", index=False)
                print(f"   -> Loaded table: {table_name} ({len(df)} rows)")
            except Exception as e:
                print(f"   [!] Error loading {f}: {e}")

        indices = [
            ("player_details", "mobile_no"),
            ("player_details", "player_reg_id"),
            ("player_details", "id"),
            ("villagemaster", "villagename"),
            ("villagemaster", "cluster_id"),
            ("clustermaster", "cluster_id"),
            ("tb_events", "id"),
            ("tb_fixtures", "disc_id"),
        ]

        for table, col in indices:
            try:
                self.conn.execute(f"CREATE INDEX idx_{table}_{col} ON {table}({col})")
            except Exception:
                pass

        self._ensure_regular_trainee_views()
        self.create_views()
        self.initialized = True
        print("[OK] DataStore Ready!")

    def _ensure_regular_trainee_views(self):
        """Alias re_tb_stadiums as tb_stadiums for spec SQL (Regular Trainee CSV pack)."""
        try:
            cur = self.conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='re_tb_stadiums'"
            )
            if cur.fetchone():
                self.conn.execute("DROP VIEW IF EXISTS tb_stadiums")
                self.conn.execute(
                    "CREATE VIEW tb_stadiums AS SELECT * FROM re_tb_stadiums"
                )
                self.conn.commit()
                print("   -> Created View: tb_stadiums (from re_tb_stadiums)")
        except Exception as e:
            print(f"   [!] tb_stadiums view: {e}")

    def create_views(self):
        print("[*] Creating Secure SQL Views for AI...")
        view_query = """
        CREATE VIEW IF NOT EXISTS view_player_unified AS
        SELECT 
            p.player_nm,
            p.player_reg_id,
            p.mobile_no,
            p.gender,
            p.player_age,
            v.villagename,
            m.mandalname,
            d.districtname,
            c.clustername,
            dis.dist_game_nm as sport_name,
            e.event_name,
            f.venue,
            f.match_date
        FROM player_details p
        LEFT JOIN villagemaster v ON p.village_id = v.id
        LEFT JOIN mandalmaster m ON p.mandal_id = m.id
        LEFT JOIN districtmaster d ON p.district_id = d.districtno
        LEFT JOIN clustermaster c ON v.cluster_id = c.cluster_id
        LEFT JOIN tb_discipline dis ON p.game_id = dis.game_id
        LEFT JOIN tb_events e ON p.event_id = e.id
        LEFT JOIN tb_fixtures f ON p.game_id = f.disc_id 
             AND p.gender = f.gender 
             AND (p.district_id = f.team1_dist_id OR p.district_id = f.team2_dist_id)
        """
        try:
            self.conn.execute(view_query)
            print("   -> Created View: view_player_unified")
        except Exception as e:
            print(f"   [!] Error creating view: {e}")

        view_rules_query = """
        CREATE VIEW IF NOT EXISTS view_sport_rules AS
        SELECT 
            dist_game_nm as sport_name,
            from_age as min_age,
            to_age as max_age,
            team_size,
            is_team,
            is_para
        FROM tb_discipline
        """
        try:
            self.conn.execute(view_rules_query)
            print("   -> Created View: view_sport_rules")
        except Exception as e:
            print(f"   [!] Error creating view_sport_rules: {e}")

    def query(self, query, params=()):
        return pd.read_sql_query(query, self.conn, params=params)

    def execute(self, query, params=()):
        self.cursor.execute(query, params)
        self.conn.commit()


def get_datastore(bot_id: str | None = None) -> DataStore:
    """
    Return the in-memory store for the given bot (defaults to request context bot id).
    """
    bid = bot_id or get_current_bot_id()
    if bid not in _stores:
        _stores[bid] = DataStore()
    return _stores[bid]
