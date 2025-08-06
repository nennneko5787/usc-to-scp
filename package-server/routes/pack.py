import gzip
import hashlib
import uuid
import zipfile
from io import BytesIO
from pathlib import Path

import requests
from fastapi import APIRouter
from fastapi.responses import Response
from objects import (
    SRL,
    BackgroundItem,
    EffectItem,
    EngineItem,
    Info,
    InfoButton,
    ItemInfo,
    ItemList,
    ItemSectionLevel,
    LevelItem,
    ParticleItem,
    SkinItem,
    UseItem,
)
from pydantic import BaseModel

router = APIRouter()


class PackRequest(BaseModel):
    title: str
    rating: int
    artists: str
    author: str
    chart: bytes
    bgm: bytes
    cover: bytes


@router.post("/pack")
def pack(model: PackRequest):
    file = BytesIO()

    response = requests.post("http://localhost:3000/convert", data=model.chart)
    model.chart = response.content

    chartId = str(uuid.uuid4())
    chartHash = hashlib.sha1(model.chart).hexdigest()
    bgmHash = hashlib.sha1(model.bgm).hexdigest()
    coverHash = hashlib.sha1(model.cover).hexdigest()

    chartGz = BytesIO()
    with gzip.GzipFile(fileobj=chartGz, mode="wb") as gz:
        gz.write(model.chart)

    engine = EngineItem(
        name="chcy-pjsekai-extended",
        source=None,
        title="PJSekai+",
        subtitle="From servers.sonolus.com/pjsekai",
        author="Nanashi. (Forked from Burrito)",
        tags=[],
        skin=SkinItem(
            name="chcy-pjsekai-extended-01",
            source=None,
            title="PJSekai+ / Type 1",
            subtitle="PJSekai Extended",
            author="Sonolus + Nanashi.",
            tags=[],
            thumbnail=SRL(
                hash="24faf30cc2e0d0f51aeca3815ef523306b627289",
                url="sonolus/repository/24faf30cc2e0d0f51aeca3815ef523306b627289",
            ),
            data=SRL(
                hash="79c9ecbc2c0c2b5ab7d43a628eb2b1fd3f2c12ff",
                url="sonolus/repository/79c9ecbc2c0c2b5ab7d43a628eb2b1fd3f2c12ff",
            ),
            texture=SRL(
                hash="880800c7ca0f8f5d036f5c684ef842c1f04fb120",
                url="sonolus/repository/880800c7ca0f8f5d036f5c684ef842c1f04fb120",
            ),
        ),
        background=BackgroundItem(
            name="chcy-pjsekai",
            source=None,
            title="Live v3",
            subtitle="プロジェクトセカイ カラフルステージ!",
            author="Burrito",
            tags=[],
            thumbnail=SRL(
                hash="e6e46022375fa7eb1bfed139922faaeb72d66049",
                url="sonolus/repository/e6e46022375fa7eb1bfed139922faaeb72d66049",
            ),
            data=SRL(
                hash="692243728c1821d56eda4985074120f262c21cee",
                url="sonolus/repository/692243728c1821d56eda4985074120f262c21cee",
            ),
            image=SRL(
                hash="4e548b12cfd3c56e8caad0299396b98a276776be",
                url="sonolus/repository/4e548b12cfd3c56e8caad0299396b98a276776be",
            ),
            configuration=SRL(
                hash="1d74186f6969df1e006736f03424994a4c1a731b",
                url="sonolus/repository/1d74186f6969df1e006736f03424994a4c1a731b",
            ),
        ),
        effect=EffectItem(
            name="chcy-pjsekai-fixed",
            source=None,
            title="PJSekai",
            subtitle="From servers.sonolus.com/pjsekai",
            author="Sonolus",
            tags=[],
            thumbnail=SRL(
                hash="e5f439916eac9bbd316276e20aed999993653560",
                url="sonolus/repository/e5f439916eac9bbd316276e20aed999993653560",
            ),
            data=SRL(
                hash="5fe75e34f82b9539bb8d3c914c4794eed057254d",
                url="sonolus/repository/5fe75e34f82b9539bb8d3c914c4794eed057254d",
            ),
            audio=SRL(
                hash="3ac52ee309090423039c307cadcea20345d96003",
                url="sonolus/repository/3ac52ee309090423039c307cadcea20345d96003",
            ),
        ),
        particle=ParticleItem(
            name="chcy-pjsekai-v3",
            source=None,
            title="PJSekai / v3",
            subtitle="From servers.sonolus.com/pjsekai",
            author="Hyeon2",
            tags=[],
            thumbnail=SRL(
                hash="e5f439916eac9bbd316276e20aed999993653560",
                url="sonolus/repository/e5f439916eac9bbd316276e20aed999993653560",
            ),
            data=SRL(
                hash="c85ee8e2e74001f4c999e38568e23d7b2e3f2dc8",
                url="sonolus/repository/c85ee8e2e74001f4c999e38568e23d7b2e3f2dc8",
            ),
            texture=SRL(
                hash="fcc05aa9086f178134019f6c92922a636740f295",
                url="sonolus/repository/fcc05aa9086f178134019f6c92922a636740f295",
            ),
        ),
        thumbnail=SRL(
            hash="e5f439916eac9bbd316276e20aed999993653560",
            url="sonolus/repository/e5f439916eac9bbd316276e20aed999993653560",
        ),
        playData=SRL(
            hash="c836efe10d10fcddf70a321f1ff5d8e9e3bf68d5",
            url="sonolus/repository/c836efe10d10fcddf70a321f1ff5d8e9e3bf68d5",
        ),
        watchData=SRL(
            hash="fc14c3113b792e2c59d5adab7f31f22e93efd692",
            url="sonolus/repository/fc14c3113b792e2c59d5adab7f31f22e93efd692",
        ),
        previewData=SRL(
            hash="bd488bbfa61b4b5b87e9ccc4865ac493dd3aabfe",
            url="sonolus/repository/bd488bbfa61b4b5b87e9ccc4865ac493dd3aabfe",
        ),
        tutorialData=SRL(
            hash="62cfca2d90e2eec015e11cd1256f94cb3ad18caa",
            url="sonolus/repository/62cfca2d90e2eec015e11cd1256f94cb3ad18caa",
        ),
        configuration=SRL(
            hash="d4a61b4c74dcce4e1f7a34b93222cbc02638124e",
            url="sonolus/repository/d4a61b4c74dcce4e1f7a34b93222cbc02638124e",
        ),
        rom=None,
    )

    level = LevelItem(
        name=chartId,
        source=None,
        rating=model.rating,
        title=model.title,
        artists=model.artists,
        author=model.author,
        engine=engine,
        tags=[],
        useSkin=UseItem(useDefault=True, item=None),
        useBackground=UseItem(useDefault=True, item=None),
        useEffect=UseItem(useDefault=True, item=None),
        useParticle=UseItem(useDefault=True, item=None),
        cover=SRL(hash=coverHash, url=f"sonolus/repository/{coverHash}"),
        bgm=SRL(hash=bgmHash, url=f"sonolus/repository/{bgmHash}"),
        data=SRL(hash=chartHash, url=f"sonolus/repository/{chartHash}"),
        preview=None,
    )

    with zipfile.ZipFile(file, "w") as zip:
        zip.mkdir("sonolus")
        zip.writestr("sonolus/package", '{"shouldUpdate":false}')
        zip.writestr(
            "sonolus/info",
            Info(
                title=model.title,
                description="Converted by https://scp-uploader.f5.si/chart-packer",
                buttons=[InfoButton(type="level")],
                configuration={},
                banner=None,
            ).model_dump_json(),
        )

        zip.mkdir("sonolus/levels")
        zip.writestr(
            "sonolus/levels/list",
            ItemList(
                pageCount=1,
                items=[level],
            ).model_dump_json(),
        )
        zip.writestr(
            "sonolus/levels/info",
            ItemInfo(
                sections=[
                    ItemSectionLevel(
                        title="#NEWEST",
                        itemType="level",
                        items=[level],
                    )
                ],
            ).model_dump_json(),
        )
        zip.writestr(
            f"sonolus/levels/{chartId}",
            level.model_dump_json(),
        )

        root = Path("repository")
        for filePath in root.glob("*"):
            if filePath.is_file() and filePath.suffix == "":
                arcName = Path("sonolus/repository") / filePath.name
                zip.write(filePath, arcName)

        zip.writestr(
            f"sonolus/repository/{coverHash}", BytesIO(model.cover).getbuffer()
        )
        zip.writestr(f"sonolus/repository/{bgmHash}", BytesIO(model.bgm).getbuffer())
        zip.writestr(f"sonolus/repository/{chartHash}", chartGz.getbuffer())

    return Response(
        file.getvalue(),
        media_type="application/octet-stream",
        headers={"Content-Disposition": f'attachment; filename="{chartId}.scp"'},
    )
