"""Generate the draft XR design, barrier and test navigation from owning sources."""
import argparse,re,hashlib
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1];OUT=Path(__file__).with_name('Human_Readable_Catalogue.md')
HANDBOOK='Inclusive_Design_Guidance_VR_XR_AR.md'
def slug(s):return re.sub(r'[^\w\- ]','',s.lower()).replace(' ','-')
def cell(s):return str(s).replace('|',r'\|').replace('\n',' ')
def render():
    for path,digest in {'tests.yaml': '6f4c4e2d237477b04b37ff42aa9684332720f11b1dfa8c87c5d63dcd5acbda2f', 'barriers.yaml': '75a67fbd33067074f37e2fccd1708a72c5aeaba4b3eb3f389f754799c062cd02', 'Inclusive_Design_Guidance_VR_XR_AR.md': '4564edb40ef56e5ee5b78c84a28bd591ceb55f381d8ed0ec5bd9456ce2cfa08d', 'Designing_accessible_agentic_XR.md': '41795905e7fee135dd7b5ecc12be9ced7d8524b98a5c8ca54030029a8b05d4a9', 'Applying_LGIR_S_to_XR_Design_Opportunities_and_Evidence.md': '0c4951ebdccc23feb171f803ad40d7969740cfa18e43e87e6d01a730aeee37a9'}.items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest, f"Review source drift: {path}"
    doc=(ROOT/HANDBOOK).read_text(encoding='utf-8')
    headings=re.findall(r'^#{1,2} (.+)$',doc,re.M)
    programme=yaml.safe_load((ROOT/'tests.yaml').read_text());barriers=yaml.safe_load((ROOT/'barriers.yaml').read_text())
    tests=programme['tests'];bb=barriers['barriers'];ids={t['id'] for t in tests};bids={b['id'] for b in bb}
    assert len(ids)==len(tests) and len(bids)==len(bb)
    assert ids=={h.split()[0] for h in headings if re.match(r'T\d+ ',h)}
    assert all(set(t['barriers'])<=bids for t in tests)
    assert all(set(b['tests'])<=ids for b in bb)
    descriptions=[
      'Discover requirements and complete setup through the agreed access route.',
      'Initiate stop, cease stimulation and recover physically without an inaccessible confirmation.',
      'Complete tasks in a supported posture, with workable fit and optical clarity.',
      'Handle devices and recover safely with declared assistance where needed.',
      'Reach all essential actions and feedback through the alternative input route.',
      'Make reliable intentional selections and confirm or correct consequential actions.',
      'Replace sustained or concurrent demands while preserving state, cancellation and meaningful timing.',
      'Bring essential content into a comfortable interaction zone without unsafe reach.',
      'Understand destination and orientation and correct wrong turns.',
      'Understand and complete the essential task nonvisually under the declared support model.',
      'Discover and read essential content across supported settings and enlargement.',
      'Understand essential audio or signed meaning without obscuring required actions.',
      'Identify the next action and recover context without undisclosed coaching.',
      'Reduce optional stimulation without losing meaning and retain accessible stop.',
      'Use an appropriate lower-motion route and record individual comfort outcomes.',
      'Keep essential AR information usable within the stated environmental envelope.',
      'Communicate tracking or permission failure, preserve work and revalidate consequential placement.',
      'Keep settings compatible and persistent as intended, with usable recovery and private reset.',
      'Sustain agreed device-specific performance and accessible degradation and recovery.',
      'Contribute to shared activity and operate protection controls without access-method penalty.',
      'Retain enough meaning and control through channel loss to complete or safely stop.',
      'Choose and withdraw assistance, distinguish helper actions and retain private recovery.',
      'Obtain advertised support consistently without unsafe workarounds.',
      'Preserve essential outcome and agency across modes, or clearly record and address differences.'
    ]
    assert len(tests)==len(descriptions) and [t['id'] for t in tests]==[f'T{i:02}' for i in range(1,len(tests)+1)]
    lines=['# XR design practices, barriers and proposed test programme','',
      'Navigation to current guidance and DRAFT barrier and acceptance-test indexes. The handbook owns full procedures and criteria. The BBC-derived barrier numbers are original research categories, not diagnoses; responses and test applicability are proposals. No entry documents executed testing, certification or a universal threshold. Confirm scope, variants, stop criteria and applicable conditions before evaluation.','',
      f'Coverage: {len(bb)} registered barriers and {len(tests)} existing proposed tests. The source notes that the BBC describes 14 barriers but lists 15; this view preserves all 15. Agentic hypotheses and comparative evaluation remain separate from the numbered test programme.','',
      '## Contents','','- [Design practices](#design-practices)','- [Identified barriers](#identified-barriers)','- [Proposed tests](#proposed-tests)','- [Agentic design and proposed evaluation](#agentic-design-and-proposed-evaluation)','','## Design practices','',
      '| Handbook chapter | Intended use |','| --- | --- |']
    practices=['Frame comparable value and agency; design the whole journey.','Map demands, recruit inclusively and distinguish exploration from validation.','Identify source-based barriers without treating proposed responses as proven.','Plan fit, posture, physical hardware and support.','Separate actions from movements and evaluate input alternatives.','Support orientation, motion choices and stopping.','Design for visual and nonvisual discovery, reading and interaction.','Provide usable communication and audio alternatives.','Reduce unnecessary cognitive, memory and sensory demands.','Address environmental variation, tracking, anchors and attention in AR.','Evaluate redundant meaning and competing access choices.','Preserve accessible state, personalisation, privacy and companion access.','Agree measurable reliability and performance in the actual pipeline.']
    chapter=[h for h in headings if re.match(r'^(?:[2-9]|1[0-4]) ',h)]
    assert len(chapter)==len(practices)
    for h,d in zip(chapter,practices):lines.append(f'| [{h}](../{HANDBOOK}#{slug(h)}) | {d} |')
    lines+=['','## Identified barriers','','Source: [barrier catalogue](../barriers.yaml) and [handbook chapter 4](../'+HANDBOOK+'#4-catalogue-of-identified-barriers). Test routes below are those recorded on each barrier record; this is not an exhaustive coverage mapping.','',
    '| Barrier ID | Demand | Proposed design responses | Recorded tests |','| --- | --- | --- | --- |']
    byid={t['id']:t for t in tests}
    def tl(id):return f'[{id}](../{HANDBOOK}#{byid[id]["anchor"]})'
    for b in bb:lines.append('| '+' | '.join([b['id']+' — '+cell(b['name']),cell(b['demand']),'; '.join(cell(r) for r in b['responses']),', '.join(tl(x) for x in b['tests'])])+' |')
    lines+=['','## Proposed tests','','Source: [draft test index](../tests.yaml). Applicability is proposed by the reviewer and must be confirmed, not an adopted scope. The summary points to each complete procedure and acceptance criteria. Do not treat a missing barrier mapping as a pass.','',
    '| Test and source procedure | Outcome to investigate | Proposed scope | Barrier IDs as recorded in test index |','| --- | --- | --- | --- |']
    for t,d in zip(tests,descriptions):
        assert t['anchor'] in {slug(h) for h in headings},t['anchor']
        details=d
        if t.get('release_blocking_if_unresolved'):details+=' Unresolved stop failure is release-blocking under the handbook.'
        if t.get('note'):details+=' '+t['note']+'.'
        lines.append('| '+' | '.join([f'[{t["id"]} — {cell(t["title"])}](../{HANDBOOK}#{t["anchor"]})',cell(details),', '.join(t['applies_to']),', '.join(t['barriers']) or 'No explicit barrier ID recorded'])+' |')
    lines+=['','Use the full [test programme and acceptance criteria](../'+HANDBOOK+'#15-test-programme-and-acceptance-criteria) and [safe sessions and release guidance](../'+HANDBOOK+'#16-safe-sessions-release-and-ongoing-improvement). Record actual build, device, input/output, preferences, conditions, assistance, observations, result and owner. Bench and expert review precede hazardous-stimulus exposure; never deliberately provoke a hazardous failure in a participant session.','',
      '## Agentic design and proposed evaluation','',
      '- [Six agentic hypotheses](../Designing_accessible_agentic_XR.md#4-six-hypotheses-about-what-could-improve): independent exploration, selective AR help, alternative action control, shared attention, adjustable exposure and participation beyond the headset. These are hypotheses, not tests or research findings.',
      '- [LGIR+S criterion crosswalk](../Applying_LGIR_S_to_XR_Design_Opportunities_and_Evidence.md#criterion-by-criterion-crosswalk): design opportunities and proposed comparative evidence; use alongside the existing XR tests rather than assigning new test IDs.',
      '- [Worked pilot proposal](../Designing_accessible_agentic_XR.md#5-worked-pilot-reviewing-a-virtual-library-entrance): illustrative planning, not observed outcomes.','',
      '## Maintenance','','Run python navigation/build_human_catalogue.py with --check to detect drift. The view is outside the curated dataset export. Review changed source pins and editorial descriptions before regenerating.','']
    return '\n'.join(lines)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--check',action='store_true');args=a.parse_args()
    value=render()
    if args.check:
        assert OUT.read_text(encoding='utf-8')==value,'Catalogue drift'
        print('XR catalogue matches barrier and test source inventory')
    else:OUT.write_text(value,encoding='utf-8')
