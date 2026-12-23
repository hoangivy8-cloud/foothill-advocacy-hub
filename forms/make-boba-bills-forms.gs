/**
 * Boba & Bills: creates the 3 Google Forms for the Foothill Student Advocacy Hub
 * and one Google Sheet that collects all their responses.
 *
 * How to run (about 2 minutes):
 * 1. Signed in as the Hub account, go to https://script.google.com and click "New project".
 * 2. Delete the sample code, paste this whole file in, and click Save.
 * 3. Pick "makeBobaBillsForms" in the function menu at the top and click Run.
 * 4. Google will ask for permission to create forms and sheets in your Drive. Allow it.
 * 5. Open "Execution log" at the bottom. Copy everything it printed and send it to Claude.
 */
function makeBobaBillsForms() {
  var topics = ['College affordability', 'Financial aid', 'Textbook costs', 'Housing insecurity',
                'Transportation', 'Mental health', 'Transfer pathways', 'Student representation'];
  var sheet = SpreadsheetApp.create('Boba & Bills responses');
  var out = [];

  // 1. Issues poll
  var poll = FormApp.create('Boba & Bills: What should we fight for next?');
  poll.setDescription('Pick up to three issues. Your answers help the Foothill Student Advocacy Hub choose what to work on. Anonymous, no sign-in needed.');
  var pick = poll.addCheckboxItem().setTitle('Your top three issues').setChoiceValues(topics).setRequired(true);
  pick.setValidation(FormApp.createCheckboxValidation().requireSelectAtMost(3).build());
  var other = poll.addTextItem().setTitle('Something else?').setHelpText('Parking, Wi-Fi, class times...');
  out.push(finish(poll, sheet, 'POLL', poll.createResponse()
    .withItemResponse(pick.createResponse([topics[0]]))
    .withItemResponse(other.createResponse('x'))));

  // 2. Feedback
  var fb = FormApp.create('Boba & Bills: How was it?');
  fb.setDescription('Two minutes, anonymous. Your feedback shapes the next Boba & Bills.');
  var rate = fb.addScaleItem().setTitle('Rate tonight in pearls').setBounds(1, 5).setLabels('Not for me', 'Loved it').setRequired(true);
  var learn = fb.addParagraphTextItem().setTitle('One thing you learned');
  var next = fb.addTextItem().setTitle('A topic you want next time');
  var more = fb.addParagraphTextItem().setTitle('Anything else?');
  out.push(finish(fb, sheet, 'FEEDBACK', fb.createResponse()
    .withItemResponse(rate.createResponse(5))
    .withItemResponse(learn.createResponse('x'))
    .withItemResponse(next.createResponse('x'))
    .withItemResponse(more.createResponse('x'))));

  // 3. Interest sign-up
  var join = FormApp.create('Foothill Student Advocacy Hub: Get involved');
  join.setDescription('Leave a way to reach you and we will send opportunities that fit your time. No account, no commitment.');
  var name = join.addTextItem().setTitle('First name');
  var email = join.addTextItem().setTitle('Email').setRequired(true);
  email.setValidation(FormApp.createTextValidation().requireTextIsEmail().build());
  var time = join.addMultipleChoiceItem().setTitle('How much time do you have?')
    .setChoiceValues(['I have 5 minutes', 'I have an hour', "I'm ready to lead"]);
  var interests = join.addCheckboxItem().setTitle("I'm interested in").setChoiceValues([
    'Helping plan Boba & Bills', 'Joining ASFC student government',
    'Region IV and SSCCC advocacy', 'Contacting legislators about bills']);
  out.push(finish(join, sheet, 'SIGNUP', join.createResponse()
    .withItemResponse(name.createResponse('x'))
    .withItemResponse(email.createResponse('x@example.com'))
    .withItemResponse(time.createResponse('I have 5 minutes'))
    .withItemResponse(interests.createResponse(['Helping plan Boba & Bills']))));

  out.push('RESPONSES SHEET ' + sheet.getUrl());
  Logger.log('\n' + out.join('\n'));
}

function finish(form, sheet, label, sample) {
  form.setCollectEmail(false);
  form.setAllowResponseEdits(false);
  form.setLimitOneResponsePerUser(false); // keeps sign-in off
  form.setConfirmationMessage('Thank you! Explore more at the Foothill Student Advocacy Hub.');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());
  return label + ' share ' + form.getPublishedUrl() + '\n' +
         label + ' edit ' + form.getEditUrl() + '\n' +
         label + ' prefill ' + sample.toPrefilledUrl();
}
