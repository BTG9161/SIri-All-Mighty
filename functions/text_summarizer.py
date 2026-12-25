import sys
from huggingface_hub import snapshot_download
from huggingface_hub.utils import disable_progress_bars

disable_progress_bars()

repo_dir = snapshot_download("Uddipan242/verbatim-sum-24m")

sys.path.insert(0, f"{repo_dir}/runtime/python")

from extractive_summarizer import ExtractiveSummarizer # pyright: ignore[reportMissingImports]

def summarize(text):
    summarizer = ExtractiveSummarizer(repo_dir)
    result = summarizer.summarize(
        text,
        target_words=1000,
        )

    return result["summary"]

if __name__=="__main__":
    print(summarize("""Skip to Main Content

    # Where teens

    make cool stuff.

    Hack Club is the world's largest nonprofit movement of teenagers making cool projects.

    Join!

    For all teens aged 13–18. By continuing, you agree to our terms.

    HACK CLUB HQ
    BURLINGTON, VT
    TO: you, a teenager anywhere on Earth Get free stickers

    ## Imagine a world where you made this:

    100,000 teens started exactly where you are. We're here to help you build your first crazy thing.

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    Deltea (16) from US made Starbird for Hack Club Milkyway.

    Try it out View source code

    Clément (17) from France made AngstromIO for Hack Club Blueprint.

    Try it out View source code

    Yessa (18) from Philippines made Specter for Hack Club Milkyway.

    Try it out View source code

    Alexander (16) from US made Brew75 for Hack Club Blueprint.

    Try it out View source code

    Andromeda, Nihaal, Rimma (18, 16, 15) from UK & US made Kamikamace for Hack Club Daydream.

    Try it out View source code

    See more projects in the 2025 magazineSee more in the magazine

    ## Imagine a world whereyou were here:

    Every event below is free, open to any teen, and happening right now. Yes, you can go.

    Don't see something you like?

    Explore all programs

    ## We've done this countless times before.

    See more on our YouTube.

    100 high school game jams in 100 cities around the world, all on the same weekend

    A 4-day hardware hackathon in GitHub HQ, San Francisco.

    100 teenagers ran a popup games cafe in Shanghai for seven days.

    ## Imagine a world where you joined Hack Club:

    Join!

    For all teens aged 13–18. By continuing, you agree to our terms.

    ## Run by teens, made possible by donors, successful with partners.

    Hack Club is free for every teenager, forever.

    Musk Foundation

    Michael Dell (CEO of Dell)

    Dr. Lisa Su (CEO of AMD)

    Tobi Lutke (CEO of Shopify)

    Tom Preston-Werner (Cofounder of GitHub)

    Hack Club is a 501(c)(3) nonprofit. Our finances are fully open — anyone can see exactly how money is spent.

    If you believe in what we're building, we'd love your support.

    Learn more & donate

    ## Everything that comes with joining.

    Hack Club isn't just events — here's what you get as part of the community.

    ### Our online community

    Chat, collaborate, and hang out with tens of thousands of teen makers from around the world. Find people working on the same weird projects as you, get help when you're stuck, or just #lounge.

    We also host AMAs with people like Sal Khan, George Hotz, and Lady Ada — people we really wanted to talk to, so we just invited them.

    Join the Slack

    ### HCB — run a nonprofit

    Got an idea for a hackathon, club, or event? HCB gives your team the financial tools to accept donations, manage money, and operate under a real 501(c)(3) umbrella — no paperwork nightmare.

    Already used by 700+ teenager-led teams running world-class events

    Start fundraising

    ### 400+ in-person clubs

    There are Hack Clubs at high schools all over the world! Each one, a place where you can make real projects with little to no experience! - no boring lectures, just you building.

    Start your own today!

    Start a club

    ### Free stuff, just for joining

    GitHub Education, Brilliant Premium, and a bunch more — all unlocked just by being part of Hack Club. No catch, no cost.

    See all perks

    ## Ready?

    Join!

    Get started with building something real.

    Explore current programs

    For all teens aged 13–18. By continuing, you agree to our terms.

    ```json
    {"@context":"https://schema.org","@type":"Organization","@id":"https://hackclub.com/#organization","name":"Hack Club","description":"Hack Club is the world's largest nonprofit movement of teenagers making cool projects.","url":"https://hackclub.com","logo":"https://assets.hackclub.com/flag-standalone.png","sameAs":["https://twitter.com/hackclub","https://github.com/hackclub","https://www.youtube.com/c/HackClubHQ","https://www.instagram.com/starthackclub","https://en.wikipedia.org/wiki/Hack_Club","https://www.wikidata.org/wiki/Q98127305"],"address":{"@type":"PostalAddress","streetAddress":"212 Battery St","addressLocality":"Burlington","addressRegion":"VT","postalCode":"05401","addressCountry":"US"},"contactPoint":{"@type":"ContactPoint","contactType":"general inquiries","email":"team@hackclub.com","telephone":"+1-855-625-4225","areaServed":"Worldwide","availableLanguage":"English"}}"""))
