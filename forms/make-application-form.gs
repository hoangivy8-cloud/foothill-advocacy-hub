/**
 * Foothill Student Advocacy Hub: creates the volunteer role application Google Form
 * and a Google Sheet that collects its responses.
 *
 * How to run (about 2 minutes):
 * 1. Signed in as the Hub account, go to https://script.google.com and click "New project".
 * 2. Delete the sample code, paste this whole file in, and click Save.
 * 3. Pick "makeRoleApplicationForm" in the function menu at the top and click Run.
 * 4. Google will ask for permission to create forms and sheets in your Drive. Allow it.
 * 5. Open "Execution log" at the bottom. Copy what it printed and send it to Claude.
 */
function makeRoleApplicationForm() {
  var form = FormApp.create('Foothill Student Advocacy Hub: Apply for a team role');
  form.setDescription(
    'Thanks for wanting to help Foothill students be heard! The Hub has two small teams, ' +
    'Marketing and Outreach, and each role comes with a clear, light weekly commitment.\n\n' +
    'This form takes about 8 minutes. After you apply, the Hub Program Director will reach out ' +
    'to set up a short interview. No sign-in needed.');
  form.setProgressBar(true);

  // ---- 1. About you
  form.addSectionHeaderItem().setTitle('About you');
  form.addTextItem().setTitle('Full name').setRequired(true);
  form.addTextItem().setTitle('What should we call you?').setHelpText('Preferred name, optional.');
  form.addTextItem().setTitle('Pronouns').setHelpText('Optional.');
  var email = form.addTextItem().setTitle('Email').setHelpText('The one you check most. We will use it to set up your interview.').setRequired(true);
  email.setValidation(FormApp.createTextValidation().requireTextIsEmail().build());
  form.addTextItem().setTitle('Phone number').setHelpText('Optional, only if you prefer texts.');
  form.addMultipleChoiceItem().setTitle('Which describes you?')
    .setChoiceValues(['ASFC senator or officer', 'Foothill student'])
    .showOtherOption(true).setRequired(true);

  // ---- 2. Roles
  form.addPageBreakItem().setTitle('Pick your role')
    .setHelpText('Choose every role you would be happy doing. You will tell us your favorite next.');
  var roles = [
    'Marketing lead: plans what we post and keeps the Marketing team on track',
    'Designer: makes flyers and Instagram posts',
    'Distributor: posts flyers around campus and shares posts online',
    'Outreach lead: plans tabling and keeps the Outreach team on track',
    'Tabler: 1-hour tabling shifts to hear from students and share the poll and survey'
  ];
  form.addCheckboxItem().setTitle('Roles I am open to').setChoiceValues(roles).setRequired(true);
  form.addListItem().setTitle('My first choice').setChoiceValues(roles).setRequired(true);

  // ---- 3. Availability
  form.addPageBreakItem().setTitle('Your availability');
  form.addCheckboxGridItem().setTitle('When are you usually free on campus?')
    .setHelpText('This helps us plan tabling shifts and check-ins. Pick all that apply.')
    .setRows(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])
    .setColumns(['Morning (8 to 12)', 'Afternoon (12 to 4)', 'Evening (after 4)']);
  form.addMultipleChoiceItem().setTitle('About how much time can you give each week?')
    .setChoiceValues(['About 1 hour', '1 to 2 hours', '2 to 3 hours', 'More than 3 hours'])
    .setRequired(true);
  form.addParagraphTextItem().setTitle('Anything we should know about your schedule?')
    .setHelpText('Work, classes, finals, a trip coming up... totally fine to share.');

  // ---- 4. Experience
  form.addPageBreakItem().setTitle('Your experience')
    .setHelpText('No experience needed! This just helps us match you to the right role.');
  form.addCheckboxItem().setTitle('Things you are comfortable with').setChoiceValues([
    'Canva or other design tools', 'Instagram or other social media', 'Writing short captions or posts',
    'Talking to students I do not know', 'Planning or organizing events', 'Leading a small group'])
    .showOtherOption(true);
  form.addParagraphTextItem().setTitle('Tell us about anything relevant you have done')
    .setHelpText('Clubs, jobs, volunteering, school projects, your own social accounts... anything counts.');
  form.addTextItem().setTitle('Link to your work (optional)')
    .setHelpText('Designers: a portfolio, Instagram or Canva link is great but not required.');

  // ---- 5. Why student voice
  form.addPageBreakItem().setTitle('Why you care');
  form.addParagraphTextItem().setTitle('Why does student voice matter to you?')
    .setHelpText('A few sentences is perfect.').setRequired(true);
  form.addParagraphTextItem().setTitle('What is one issue at Foothill or in California you want students to speak up about?');

  // ---- 6. Commitment
  form.addPageBreakItem().setTitle('Our commitment to each other')
    .setHelpText('Each role is small on purpose so it fits a busy student life. In return we ask for steady follow-through.');
  var commit = form.addCheckboxItem().setTitle('Please check each one').setChoiceValues([
    'I can do one small task each week.',
    'I can join a 15-minute check-in every other week.',
    'I understand that after two missed tasks, my spot passes to the next applicant.'
  ]).setRequired(true);
  commit.setValidation(FormApp.createCheckboxValidation().requireSelectExactly(3)
    .setHelpText('Please check all three to apply. If one does not work for you right now, you are welcome to apply later!').build());

  // ---- 7. Interview
  form.addPageBreakItem().setTitle('Let\'s meet')
    .setHelpText('Interviews are short, friendly chats (about 15 minutes). Pick the times that usually work.');
  form.addCheckboxGridItem().setTitle('Interview times that work for you')
    .setRows(['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'])
    .setColumns(['Morning', 'Afternoon', 'Evening']).setRequired(true);
  form.addMultipleChoiceItem().setTitle('How would you like to meet?')
    .setChoiceValues(['In person on campus', 'Zoom', 'Either works']).setRequired(true);
  form.addParagraphTextItem().setTitle('Anything else you want us to know?');

  form.setCollectEmail(false);
  form.setAllowResponseEdits(false);
  form.setLimitOneResponsePerUser(false); // keeps sign-in off
  form.setConfirmationMessage('Thank you for applying! We will email you soon to set up a short interview. ' +
    'Until then, explore the Foothill Student Advocacy Hub.');

  var sheet = SpreadsheetApp.create('Hub role applications');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  Logger.log('\nAPPLY share ' + form.getPublishedUrl() +
             '\nAPPLY edit ' + form.getEditUrl() +
             '\nRESPONSES SHEET ' + sheet.getUrl());
}
