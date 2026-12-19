# blog_project_repo
Blog project with the features; Categories, Featured image, Article content, Comments, Search posts, Pagination.

	Stage 1: The Bootstrap template was download and put in this project's folder I created, then, I set-up my virtual environment on my laptop to install every Django app(Django, Django-pillow, etcetera) that needed for this project. The virtual environment was activated and the project(config) was created and tested when the server was run and then created the apps(accounts, blog, dashboard) needed for this project. Then the folders, like the templates, static & media were created too and structured
NEXT Database Design: The models and relationships were planned and designed.
NEXT.  Configure seetings.py
NEXT. Created the base template (templates/base.html)
NEXT. Create homepage (templates/home.html)
NEXT. Add CSS (static/css/style.css

	Stage 2: Create the database models: We'll use four main database entities; User(Django's built-in user model), Category(Article categories), Post(Published and draft articles), Comment(Comments made by users on articles).
NEXT. Create the Category model (blog/models.py) with use of the;
- CharField: Stores the category name.
- SlugField: Creates a URL-friendly category identifier.
- TextField: Stores the category description.
- __str__: Displays the category name in Django Admin.
NEXT. Create the Post model with these relationships;
- author: Each post belongs to one user.
- category: Each post belongs to one category.
- related_name='posts': Allows us to retrieve all posts belonging to a particular user or category.
- on_delete=models.CASCADE: Deleting a user deletes their posts.
- ImageField: Stores the location of an uploaded image, not the image itself.
NEXT. Create the Comment model, allowing multiple users to comment on a single post.
NEXT. Register the models in Django admin (blog/admin.py)
NEXT. Create database migrations then migrate.
NEXT. Create person administrator account.

	Stage 3: User Authentication: Our authentication system will have;
1. User registration.
2. Password confirmation.
3. Password validation.
4. Login.
5. Logout.
6. Username display.
7. Protected pages for authenticated users.

NEXT. Create the registration form (accounts/forms.py)
We used these for;
- UserCreationForm handles password creation and validation.
- password1 collects the password.
- password2 verifies the password.
- clean_email() prevents duplicate email addresses.
Django also checks password strength using the configured password validators.
NEXT. Create the authentication views (accounts/views.py). Notice that logout uses POST rather than GET. This is important for security.
NEXT. Configure authentication URLS (accounts/urls.py) and reupdated my config/urls.py
NEXT. Temporary blog/urls.py and dashboard/urls.py were created
NEXT. Create the signup page (templates/accounts/signup.html)
NEXT. Create the login page (templates/accounts/login.html)
NEXT. Display Django messages (templates/base.html). Here, a set of codes were added to allow Django to display success and error notifications.
NEXT. Add Bootstrap styling to authentication forms (static/css/style.css)
NEXT. Test the authentication system
Test the following scenarios:
Test ---	Expected result
Register a new username ---	Account created
Enter mismatched passwords ---	Validation error
Enter weak password ---	Validation error
Register an existing email ---	Validation error
Login with correct credentials ---	Login successful
Login with incorrect credentials ---	Error displayed
Logout using the button ---	User logged out
Visit dashboard while logged out ---	Redirect to login

Important: Your dashboard view is not implemented yet, so successful registration and login will redirect to a dashboard URL that we'll build in.  Don't worry if you encounter a temporary 404 there.

WARNING!!! registration and login did not work successfully AND this was how it was fixed 
1. Create a temporary dashboard views & urls (dashboard/views.py & dashboard/urls.py)
2. Create template (templates/dashboard/dashboard.html)
3. Create homepage view (blog/views.py)
4. Configure the blog URLS (blog/urls.py)
5. Testing

How the authentication flow should work:
Registration page - Account successfully created - Automatically logged in - User dashboard - Visit magazine homepage

	N|B: One important improvement; In the accounts/views.py, make sure login redirects safely to the dashboard.
We'll later implement Django's next parameter so users can return to the page they originally wanted to access.

	Stage 4: Dynamic magazine homepage.
These will be implemented:
- Featured articles.
- Latest articles.
- Article images.
- Author usernames.
- Publication dates.
- Categories.
- Search functionality.
- Individual article pages.
- Pagination

NEXT. Update the homepage view (blog/views.py)
This updated view now:
- Retrieves published articles from your database.
- Searches titles, content, categories, and authors.
- Displays one featured article.
- Shows six latest articles per page.
- Prevents visitors from viewing another user's draft.
NEXT. Configure the URLS (blog/urls.py);The post_detail URL is important because the Post model already uses it in get_absolute_url().
NEXT. Update the homepage template (templates/home.html).
NEXT. Create the article detail page; Inside templates/blog/, create a new file named post_detail.html.
NEXT. The homepage is tested

	Stage 5: Complete Author Dashboard (CRUD System);
CRUD means:
- Create: Write a new article.
- Read: View your articles.
- Update: Edit an existing article.
- Delete: Remove an article.
We'll also implement ownership protection so users can only edit or delete their own posts.
NEXT. Create the post form; Open dashboard/ and create a new file called forms.py.(dashboard/forms.py). This form uses your existing Post model. Django will handle validation and saving.
NEXT. Update dashboard views(dashboard/views.py); codes were added to ensure that a user cannot edit or delete another user's article by changing the URL.
NEXT. Configure dashboard URLS (dashboard/urls.py)
NEXT. Build the dashboard interface (templates/dashboard/dashboard.html)
NEXT. Create the article form template (templates/dashboard/post_form.html)
NEXT. Create the delete confirmation page (templates/dashboard/delete_post.html)
NEXT. Test your CRUD system;
CRUD testing checklist:
[ ] Create a new article with an image.
[ ] Save an article as a draft.
[ ] Publish an article and check the homepage.
[ ] Edit an existing article.
[ ] Delete an article after confirmation.
[ ] Create a second user and verify they cannot edit the first user's articles. ALL SUCCESSFUL

	Stage 6: Comments and Likes System. 
We'll implement:
1. Logged-in users can comment on articles.
2. Users can like and unlike articles.
3. Each article displays its total likes.
4. Users cannot like the same article multiple times.
5. Article authors can view comments on their posts.

Next. Update the Post model(blog/models.py): A relationship will be added to the Post model for it to support multiple users liking an article.
NEXT. Create a comment form (blog/forms.py)
NEXT. Create comment and like views (blog/views.py)
NEXT. Update the article detail view (post_detail_view) with the comment data and form
NEXT. Configure URLS (blog/urls.py)
NEXT. Update your article detail template (templates/blog/post_detail.html)
NEXT. Run migrations & runserver

	Stage 7: Advanced Search, Category Filtering, and Pagination Improvements
The blog will now allow visitors to:
1. Search articles by title, content, or author.
2. Filter articles by category.
3. Navigate through articles page by page.
4. Combine search and category filters.

NEXT. Update (blog/views.py); the Paginator and Q were imported
NEXT. Add category navigation (templates/home.html);codes were added underneath the search form
NEXT. Preserve search when filtering; Update the category links so they preserve the search query, add the All stories link
NEXT. Improve pagination (home.html)
NEXT. Test your features
