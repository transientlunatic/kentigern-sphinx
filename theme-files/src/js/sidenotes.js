/**
 * Margin notes
 *
 * On wide screens, shows each footnote beside the line that first cites it.
 * The styles are in measure.scss. The ordinary footnotes stay in the page: they
 * are what narrow screens, print and readers without JavaScript see.
 */

const wide = window.matchMedia('(min-width: 1400px)')

// Places with no clear margin beside them
const NO_MARGIN = 'table, figure, h1, h2, h3, h4, h5, h6, dt, .sidebar, .full-width'

function makeNote(footnote, number) {
    const note = document.createElement('span')
    note.className = 'sidenote'
    note.setAttribute('role', 'note')

    const label = document.createElement('span')
    label.className = 'sidenote-number'
    label.textContent = number
    note.append(label)

    for (const child of footnote.children) {
        if (child.matches('.label, .backrefs')) continue
        const copy = child.cloneNode(true)
        copy.removeAttribute('id')
        copy.querySelectorAll('[id]').forEach(el => el.removeAttribute('id'))
        note.append(copy)
    }
    return note
}

// A paragraph in a list or a box ends further left or right than one in the
// main text. Shift its note by the difference, so that all the notes line up.
function align(note) {
    const block = note.closest('p')
    const section = note.closest('section')
    const measure = parseFloat(getComputedStyle(block).maxWidth)
    const usual = section.getBoundingClientRect().left + measure
    const shift = block.getBoundingClientRect().right - usual
    note.style.setProperty('--note-shift', `${shift}px`)
}

document.addEventListener('DOMContentLoaded', () => {
    const notes = new Map()

    document.querySelectorAll('.content section a.footnote-reference').forEach(ref => {
        const footnote = document.getElementById(decodeURIComponent(ref.hash.slice(1)))
        if (!footnote) return

        if (!notes.has(footnote)) {
            if (!ref.closest('p') || ref.closest(NO_MARGIN)) return
            const note = makeNote(footnote, ref.textContent.replace(/[[\]]/g, ''))
            ref.after(note)
            notes.set(footnote, note)
            footnote.classList.add('in-margin')
        }

        // The footnote is hidden when its note is showing, so go there instead.
        ref.addEventListener('click', event => {
            if (!wide.matches) return
            event.preventDefault()
            notes.get(footnote).scrollIntoView({ block: 'nearest' })
        })
    })

    // Hide the "Footnotes" heading too, once nothing is left below it.
    document.querySelectorAll('.footnote-list').forEach(list => {
        if (!list.querySelector('.footnote:not(.in-margin)')) {
            list.classList.add('in-margin')
            if (list.previousElementSibling?.matches('p.rubric')) {
                list.previousElementSibling.classList.add('in-margin')
            }
        }
    })

    const alignAll = () => wide.matches && notes.forEach(align)
    alignAll()
    wide.addEventListener('change', alignAll)
})
