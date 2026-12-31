from dataclasses import dataclass


@dataclass(frozen=True)
class GameConfig:
    game_id: str
    output_file: str
    base_url: str
    sources: dict[str, str]
    lang: str
    gamebiz: str
    region: str


GAMES: dict[str, GameConfig] = {
    "HSR": GameConfig(
        game_id="HSR",
        output_file="HSR.txt",
        base_url="https://sg-hkrpg-api.hoyoverse.com/common/apicdkey/api/webExchangeCdkey?",
        sources={
            "prydwen": "https://www.prydwen.gg/star-rail/",
            "gamesradar": "https://www.gamesradar.com/honkai-star-rail-codes-redeem/",
            "game8": "https://game8.co/games/Honkai-Star-Rail/archives/410296",
            "pcgamer": "https://www.pcgamer.com/honkai-star-rail-codes/",
            "eurogamer": "https://www.eurogamer.net/honkai-star-rail-codes-livestream-active-working-how-to-redeem-9321",
            "fandom": "https://honkai-star-rail.fandom.com/wiki/Redemption_Code",
        },
        lang="en",
        gamebiz="hkrpg_global",
        region="prod_official_usa",
    ),
    "GENSHIN": GameConfig(
        game_id="GENSHIN",
        output_file="GENSHIN.txt",
        base_url="https://public-operation-hk4e.hoyoverse.com/common/apicdkey/api/webExchangeCdkey?",
        sources={
            "gamesradar": "https://www.gamesradar.com/genshin-impact-codes-redeem/",
            "game8": "https://game8.co/games/Genshin-Impact/archives/304759",
            "eurogamer": "https://www.eurogamer.net/genshin-impact-codes-livestream-active-working-how-to-redeem-9026",
            "fandom": "https://genshin-impact.fandom.com/wiki/Promotional_Code",
        },
        lang="en",
        gamebiz="hk4e_global",
        region="os_usa",
    ),
    "ZZZ": GameConfig(
        game_id="ZZZ",
        output_file="ZZZ.txt",
        base_url="https://public-operation-nap.hoyoverse.com/common/apicdkey/api/webExchangeCdkey?",
        sources={
            "gamesradar": "https://www.gamesradar.com/games/action-rpg/zenless-zone-zero-codes/",
            "game8": "https://game8.co/games/Zenless-Zone-Zero/archives/435683",
            "pcgamer": "https://www.pcgamer.com/games/action/zenless-zone-zero-codes/",
            "eurogamer": "https://www.eurogamer.net/zenless-zone-zero-codes-how-to-redeem",
            "fandom": "https://zenless-zone-zero.fandom.com/wiki/Redemption_Code",
        },
        lang="en",
        gamebiz="nap_global",
        region="prod_gf_us",
    ),
}
