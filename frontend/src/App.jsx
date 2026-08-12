
import React, { useEffect, useState } from 'react';
import {
  Routes,
  Route,
  Navigate,
  Link,
  useLocation,
  useNavigate,
  useParams
} from 'react-router-dom';

import {
  ArrowRight,
  BarChart3,
  Bot,
  Check,
  Clock3,
  Home as HomeIcon,
  LogOut,
  Menu,
  MessageCircle,
  Moon,
  Plus,
  Settings as SettingsIcon,
  Sparkles,
  Sun,
  User,
  X
} from 'lucide-react';

import {
  register,
  login,
  getPlans,
  recommend,
  getHistory,
  getChat,
  sendChat
} from './api';


/* =========================================================
   DEFAULT RECOMMENDATION VALUES
========================================================= */

const initial = {
  team_size: 5,
  monthly_budget: 40,
  usage: 'medium',
  goal: 'analytics',
  support: 'priority'
};


/* =========================================================
   LOGO
========================================================= */

function Logo() {
  return (
    <div className="logo">
      <div className="logo-mark">
        <Sparkles size={16} />
      </div>

      <b>
        PlanWise <i>AI</i>
      </b>
    </div>
  );
}


/* =========================================================
   THEME TOGGLE
========================================================= */

function ThemeToggle() {
  const [dark, setDark] = useState(
    localStorage.getItem('pw_theme') === 'dark'
  );

  useEffect(() => {
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    localStorage.setItem(
      'pw_theme',
      dark ? 'dark' : 'light'
    );
  }, [dark]);

  return (
    <button
      className="icon"
      aria-label="Toggle theme"
      onClick={() => setDark((value) => !value)}
    >
      {dark ? <Sun size={17} /> : <Moon size={17} />}
    </button>
  );
}


/* =========================================================
   LOGIN / REGISTER
========================================================= */

function Auth({ mode, onAuth }) {
  const loginMode = mode === 'login';

  const [form, setForm] = useState(
    loginMode
      ? {
          email: '',
          password: ''
        }
      : {
          name: '',
          email: '',
          password: ''
        }
  );

  const [error, setError] = useState('');

  const nav = useNavigate();

  const submit = async (e) => {
    e.preventDefault();

    setError('');

    try {
      const data = loginMode
        ? await login(form)
        : await register(form);

      localStorage.setItem(
        'pw_user',
        JSON.stringify(data.user)
      );

      localStorage.setItem(
        'pw_token',
        data.token
      );

      onAuth(data.user);

      nav('/');
    } catch (err) {
      setError(
        err?.message || 'Something went wrong.'
      );
    }
  };

  return (
    <div className="auth">

      <section className="auth-left">

        <Logo />

        <div>
          <span className="eyebrow">
            <Sparkles size={14} />
            Intelligent pricing guidance
          </span>

          <h1>
            Choose with confidence.
          </h1>

          <p>
            PlanWise AI turns complex pricing
            choices into a simple, explainable
            conversation.
          </p>
        </div>

        <small>
          Needs → Analysis → Recommendation
        </small>

      </section>


      <section className="auth-right">

        <div className="auth-box">

          <div className="mobile-logo">
            <Logo />
          </div>

          <h2>
            {loginMode
              ? 'Welcome back'
              : 'Create your account'}
          </h2>

          <p>
            {loginMode
              ? 'Continue your plan discovery.'
              : 'Start choosing smarter plans.'}
          </p>


          {error && (
            <div className="error">
              {error}
            </div>
          )}


          <form onSubmit={submit}>

            {!loginMode && (
              <label>
                Name

                <input
                  required
                  value={form.name}
                  onChange={(e) =>
                    setForm({
                      ...form,
                      name: e.target.value
                    })
                  }
                />
              </label>
            )}


            <label>
              Email

              <input
                required
                type="email"
                value={form.email}
                onChange={(e) =>
                  setForm({
                    ...form,
                    email: e.target.value
                  })
                }
              />
            </label>


            <label>
              Password

              <input
                required
                minLength="6"
                type="password"
                value={form.password}
                onChange={(e) =>
                  setForm({
                    ...form,
                    password: e.target.value
                  })
                }
              />
            </label>


            <button
              className="primary full"
              type="submit"
            >
              {loginMode
                ? 'Sign in'
                : 'Create account'}

              <ArrowRight size={16} />
            </button>

          </form>


          <p className="switch">

            {loginMode
              ? "Don't have an account? "
              : 'Already have an account? '}

            <Link
              to={
                loginMode
                  ? '/register'
                  : '/login'
              }
            >
              {loginMode
                ? 'Register'
                : 'Sign in'}
            </Link>

          </p>

        </div>

      </section>

    </div>
  );
}


/* =========================================================
   MAIN APP
========================================================= */

function App() {
  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(
        localStorage.getItem('pw_user')
      );
    } catch {
      return null;
    }
  });


  if (!user) {
    return (
      <Routes>

        <Route
          path="/register"
          element={
            <Auth
              mode="register"
              onAuth={setUser}
            />
          }
        />

        <Route
          path="*"
          element={
            <Auth
              mode="login"
              onAuth={setUser}
            />
          }
        />

      </Routes>
    );
  }


  return (
    <Shell
      user={user}
      logout={() => {
        localStorage.removeItem('pw_user');
        localStorage.removeItem('pw_token');
        setUser(null);
      }}
    />
  );
}


/* =========================================================
   APPLICATION SHELL
========================================================= */

function Shell({ user, logout }) {

  const [mobile, setMobile] = useState(false);

  const [history, setHistory] = useState([]);


  /*
    IMPORTANT FIX:

    Do not pass refresh directly to useEffect.

    The previous code did:

      useEffect(refresh, []);

    refresh() returns a Promise, which React interpreted
    as a cleanup function.

    That caused:

      Uncaught TypeError: destroy is not a function
  */

  const refresh = () => {
    getHistory(user.id)
      .then(setHistory)
      .catch(() => {
        setHistory([]);
      });
  };


  useEffect(() => {
    refresh();
  }, [user.id]);


  return (
    <div className="app">

      <Sidebar
        user={user}
        history={history}
        mobile={mobile}
        close={() => setMobile(false)}
        logout={logout}
      />


      <div className="content">

        <header>

          <button
            className="icon menu"
            onClick={() => setMobile(true)}
          >
            <Menu size={18} />
          </button>

          <div className="grow" />

          <span className="top-name">
            {user.name}
          </span>

          <div className="avatar">
            {user.name?.[0]?.toUpperCase() || 'U'}
          </div>

          <ThemeToggle />

        </header>


        <Routes>

          <Route
            path="/"
            element={<Home />}
          />

          <Route
            path="/recommend"
            element={<Recommend />}
          />

          <Route
            path="/chat"
            element={
              <Chat
                user={user}
                refresh={refresh}
              />
            }
          />

          <Route
            path="/chat/:id"
            element={
              <Chat
                user={user}
                refresh={refresh}
              />
            }
          />

          <Route
            path="/plans"
            element={<Plans />}
          />

          <Route
            path="/profile"
            element={
              <Profile user={user} />
            }
          />

          <Route
            path="/settings"
            element={<SettingsPage />}
          />

          <Route
            path="*"
            element={
              <Navigate
                to="/"
                replace
              />
            }
          />

        </Routes>

      </div>

    </div>
  );
}


/* =========================================================
   SIDEBAR
========================================================= */

function Sidebar({
  user,
  history,
  mobile,
  close,
  logout
}) {

  const loc = useLocation();


  /*
    IMPORTANT FIX:

    Home is the React page component.

    The Lucide icon is called HomeIcon.

    Therefore use HomeIcon here.
  */

  const nav = [
    ['/', 'Home', HomeIcon],
    ['/recommend', 'Recommend', Sparkles],
    ['/chat', 'Chat', MessageCircle],
    ['/plans', 'Plans', BarChart3],
    ['/profile', 'Profile', User]
  ];


  return (
    <aside
      className={
        'side ' +
        (mobile ? 'mobile' : '')
      }
    >

      <div className="side-top">

        <Logo />

        <button
          className="icon close"
          onClick={close}
        >
          <X size={17} />
        </button>

      </div>


      <Link
        className="new"
        to="/chat"
        onClick={close}
      >
        <Plus size={16} />
        New chat
      </Link>


      <nav>

        {nav.map(
          ([path, name, Icon]) => (

            <Link
              key={path}
              to={path}
              onClick={close}
              className={
                'nav ' +
                (
                  loc.pathname === path
                    ? 'active'
                    : ''
                )
              }
            >
              <Icon size={16} />
              {name}
            </Link>

          )
        )}

      </nav>


      <div className="hist-title">

        <Clock3 size={13} />

        Recent chats

      </div>


      <div className="history">

        {history.length ? (

          history
            .slice(0, 10)
            .map((h) => (

              <Link
                key={h.id}
                to={'/chat/' + h.id}
                onClick={close}
              >

                <MessageCircle size={12} />

                <span>
                  {h.title}
                </span>

              </Link>

            ))

        ) : (

          <small>
            No previous chats yet
          </small>

        )}

      </div>


      <div className="side-bottom">

        <Link
          className="nav"
          to="/settings"
          onClick={close}
        >
          <SettingsIcon size={16} />
          Settings
        </Link>


        <button
          className="nav"
          onClick={logout}
        >
          <LogOut size={16} />
          Log out
        </button>


        <div className="mini-user">

          <div className="avatar">
            {user.name?.[0]?.toUpperCase() || 'U'}
          </div>

          <span>

            <b>
              {user.name}
            </b>

            <small>
              {user.email}
            </small>

          </span>

        </div>

      </div>

    </aside>
  );
}


/* =========================================================
   HOME DASHBOARD
========================================================= */

function Home() {

  const nav = useNavigate();


  return (
    <main>

      <div className="hero">

        <div>

          <span className="eyebrow">
            <Sparkles size={14} />
            Plan intelligence
          </span>

          <h1>
            Choose the plan that fits.
          </h1>

          <p>
            Answer a few questions and let
            PlanWise AI explain the best option
            for you.
          </p>

        </div>


        <button
          className="primary"
          onClick={() => nav('/recommend')}
        >
          Start recommendation
          <ArrowRight size={16} />
        </button>

      </div>


      <div className="cards three">

        <Info
          icon={Sparkles}
          title="Personalized"
          text="Uses team size, budget, usage, goals and support."
        />

        <Info
          icon={Check}
          title="Explainable"
          text="See exactly why the recommendation fits."
        />

        <Info
          icon={MessageCircle}
          title="Conversational"
          text="Ask follow-up questions whenever you need."
        />

      </div>


      <div className="cards two">

        <section className="surface journey">

          <h2>
            How it works
          </h2>

          <p>
            From your needs to a confident decision.
          </p>


          {[
            [
              '01',
              'Tell us about you',
              'Answer five simple questions.'
            ],
            [
              '02',
              'Analyze the plans',
              'A transparent scoring engine compares tiers.'
            ],
            [
              '03',
              'Get your answer',
              'See reasons, alternatives and upgrade guidance.'
            ]
          ].map((x) => (

            <div
              className="step"
              key={x[0]}
            >

              <b>
                {x[0]}
              </b>

              <div>

                <strong>
                  {x[1]}
                </strong>

                <p>
                  {x[2]}
                </p>

              </div>

            </div>

          ))}

        </section>


        <section className="surface ask">

          <Bot size={25} />

          <h3>
            Have a question?
          </h3>

          <p>
            Ask about pricing, differences,
            features or upgrades.
          </p>

          <button
            className="secondary"
            onClick={() => nav('/chat')}
          >
            Open chatbot
            <ArrowRight size={15} />
          </button>

        </section>

      </div>

    </main>
  );
}


/* =========================================================
   INFO CARD
========================================================= */

function Info({
  icon: Icon,
  title,
  text
}) {

  return (
    <section className="surface info">

      <div className="soft">
        <Icon size={18} />
      </div>

      <h3>
        {title}
      </h3>

      <p>
        {text}
      </p>

    </section>
  );
}


/* =========================================================
   PAGE TITLE
========================================================= */

function Title({
  label,
  title,
  text
}) {

  return (
    <div className="title">

      <span className="eyebrow">
        <Sparkles size={14} />
        {label}
      </span>

      <h1>
        {title}
      </h1>

      <p>
        {text}
      </p>

    </div>
  );
}


/* =========================================================
   RECOMMENDATION PAGE
========================================================= */

function Recommend() {

  const [form, setForm] = useState(initial);

  const [result, setResult] = useState(null);

  const [busy, setBusy] = useState(false);


  const update = (key, value) => {
    setForm((current) => ({
      ...current,
      [key]: value
    }));
  };


  const submit = async (e) => {

    e.preventDefault();

    setBusy(true);

    try {

      const response =
        await recommend(form);

      setResult(response);

    } catch (err) {

      alert(
        err?.message ||
        'Unable to generate recommendation.'
      );

    } finally {

      setBusy(false);

    }
  };


  return (
    <main>

      <Title
        label="Recommendation"
        title="Find your best-fit plan."
        text="Answer a few questions. PlanWise handles the comparison."
      />


      <div className="rec-grid">

        <section className="surface form">

          <h2>
            Your requirements
          </h2>

          <p>
            These inputs drive the transparent
            recommendation engine.
          </p>


          <label>

            Team size

            <div className="range">

              <input
                type="range"
                min="1"
                max="100"
                value={form.team_size}
                onChange={(e) =>
                  update(
                    'team_size',
                    Number(e.target.value)
                  )
                }
              />

              <span>
                {form.team_size} users
              </span>

            </div>

          </label>


          <label>

            Monthly budget

            <div className="range">

              <input
                type="range"
                min="0"
                max="150"
                value={form.monthly_budget}
                onChange={(e) =>
                  update(
                    'monthly_budget',
                    Number(e.target.value)
                  )
                }
              />

              <span>
                ${form.monthly_budget}
              </span>

            </div>

          </label>


          <div className="tw">

            <label>

              Usage

              <select
                value={form.usage}
                onChange={(e) =>
                  update(
                    'usage',
                    e.target.value
                  )
                }
              >
                <option value="light">
                  light
                </option>

                <option value="medium">
                  medium
                </option>

                <option value="heavy">
                  heavy
                </option>

              </select>

            </label>


            <label>

              Goal

              <select
                value={form.goal}
                onChange={(e) =>
                  update(
                    'goal',
                    e.target.value
                  )
                }
              >

                <option value="basics">
                  basics
                </option>

                <option value="analytics">
                  analytics
                </option>

                <option value="collaboration">
                  collaboration
                </option>

                <option value="automation">
                  automation
                </option>

              </select>

            </label>

          </div>


          <label>

            Support

            <div className="choices">

              {[
                'community',
                'priority',
                'dedicated'
              ].map((value) => (

                <button
                  key={value}
                  type="button"
                  className={
                    'choice ' +
                    (
                      form.support === value
                        ? 'on'
                        : ''
                    )
                  }
                  onClick={() =>
                    update(
                      'support',
                      value
                    )
                  }
                >
                  {value}
                </button>

              ))}

            </div>

          </label>


          <button
            className="primary full"
            type="button"
            onClick={submit}
          >

            {busy
              ? 'Analyzing…'
              : 'Recommend my plan'}

            <ArrowRight size={16} />

          </button>

        </section>


        {result ? (

          <RecommendationResult
            result={result}
          />

        ) : (

          <div className="surface empty">

            <Sparkles size={25} />

            <h3>
              Your recommendation will appear here
            </h3>

            <p>
              Plan, reasoning, alternatives and
              upgrade path.
            </p>

          </div>

        )}

      </div>

    </main>
  );
}


/* =========================================================
   RECOMMENDATION RESULT
========================================================= */

function RecommendationResult({
  result
}) {

  return (
    <div className="result">

      <section className="surface result-card">

        <div className="result-head">

          <div>

            <small>
              RECOMMENDED PLAN
            </small>

            <h2>
              {result.plan.name}
            </h2>

            <p>
              {result.plan.tagline}
            </p>

          </div>


          <div className="score">

            {result.score}%

            <small>
              fit
            </small>

          </div>

        </div>


        <div className="price">

          $
          {Number(result.plan.price).toFixed(0)}

          <small>
            / month
          </small>

        </div>


        <h3>
          Why this plan?
        </h3>


        {result.reasons.map(
          (reason, index) => (

            <div
              className="reason"
              key={index}
            >

              <span>
                <Check size={13} />
              </span>

              <div>

                <b>
                  {reason.title}
                </b>

                <p>
                  {reason.detail}
                </p>

              </div>

            </div>

          )
        )}


        <div className="upgrade">

          <b>
            Upgrade path
          </b>

          <p>
            {result.upgrade_hint}
          </p>

        </div>

      </section>


      <section className="surface alternatives">

        <h3>
          Alternative plans
        </h3>


        <div className="alt-grid">

          {result.alternatives.map(
            (plan) => (

              <div
                className="alt"
                key={plan.code}
              >

                <b>
                  {plan.name}
                </b>

                <strong>

                  $
                  {Number(plan.price).toFixed(0)}

                  <small>
                    /mo
                  </small>

                </strong>

                <p>
                  {plan.best_for}
                </p>

              </div>

            )
          )}

        </div>

      </section>

    </div>
  );
}


/* =========================================================
   CHAT
========================================================= */

function Chat({
  user,
  refresh
}) {

  const { id } = useParams();

  const [chatId, setChatId] =
    useState(
      id ? Number(id) : null
    );

  const [messages, setMessages] =
    useState([
      {
        role: 'assistant',
        content:
          "Hi! I'm PlanWise AI. Tell me your team size, budget, usage and goal, or ask me to compare plans."
      }
    ]);

  const [input, setInput] =
    useState('');

  const [busy, setBusy] =
    useState(false);


  useEffect(() => {

    if (id) {

      getChat(Number(id))
        .then((data) => {

          setChatId(data.id);

          setMessages(data.messages);

        })
        .catch(() => {});

    } else {

      setChatId(null);

      setMessages([
        {
          role: 'assistant',
          content:
            "Hi! I'm PlanWise AI. Tell me your team size, budget, usage and goal, or ask me to compare plans."
        }
      ]);

    }

  }, [id]);


  const submit = async (e) => {

    e.preventDefault();

    const text = input.trim();

    if (!text || busy) {
      return;
    }


    setMessages((messages) => [
      ...messages,
      {
        role: 'user',
        content: text
      }
    ]);

    setInput('');

    setBusy(true);


    try {

      const data = await sendChat({
        user_id: user.id,
        chat_id: chatId,
        message: text
      });


      setChatId(data.chat_id);


      setMessages((messages) => [
        ...messages,
        {
          role: 'assistant',
          content: data.reply
        }
      ]);


      refresh();

    } catch (err) {

      setMessages((messages) => [
        ...messages,
        {
          role: 'assistant',
          content:
            'I could not reach the assistant. Please check that the backend is running.'
        }
      ]);

    } finally {

      setBusy(false);

    }
  };


  const newChat = () => {

    setChatId(null);

    setMessages([
      {
        role: 'assistant',
        content:
          'New conversation started. What plan decision can I help with?'
      }
    ]);

  };


  return (
    <main className="chat-page">

      <div className="row-title title">

        <div>

          <span className="eyebrow">

            <Bot size={14} />

            Conversational assistant

          </span>

          <h1>
            {chatId
              ? 'Previous conversation'
              : 'Ask PlanWise AI'}
          </h1>

          <p>
            Your previous conversations are
            available in the sidebar.
          </p>

        </div>


        <button
          className="secondary"
          onClick={newChat}
        >
          <Plus size={15} />
          New chat
        </button>

      </div>


      <section className="surface chat">

        <div className="messages">

          {messages.map(
            (message, index) => (

              <div
                key={index}
                className={
                  'msg ' +
                  message.role
                }
              >

                <div className="chat-avatar">

                  {message.role ===
                  'assistant' ? (
                    <Sparkles size={13} />
                  ) : (
                    user.name?.[0]?.toUpperCase() ||
                    'U'
                  )}

                </div>

                <div className="bubble">
                  {message.content}
                </div>

              </div>

            )
          )}


          {busy && (
            <small className="typing">
              PlanWise is thinking…
            </small>
          )}

        </div>


        <form
          className="chat-form"
          onSubmit={submit}
        >

          <input
            value={input}
            onChange={(e) =>
              setInput(e.target.value)
            }
            placeholder="Ask about plans, pricing, features or upgrades…"
          />

          <button
            type="submit"
            aria-label="Send"
          >
            <ArrowRight size={17} />
          </button>

        </form>

      </section>

    </main>
  );
}


/* =========================================================
   PLANS
========================================================= */

function Plans() {

  const [plans, setPlans] =
    useState([]);


  useEffect(() => {

    getPlans()
      .then(setPlans)
      .catch(() => {
        setPlans([]);
      });

  }, []);


  return (
    <main>

      <Title
        label="Plan library"
        title="Compare plans clearly."
        text="Simulated pricing and features for the PlanWise AI demo."
      />


      <div className="plans">

        {plans.map((plan, index) => (

          <section
            key={plan.code}
            className={
              'surface plan ' +
              (index === 1
                ? 'featured'
                : '')
            }
          >

            {index === 1 && (
              <em>
                Most balanced
              </em>
            )}


            <small>
              {plan.best_for}
            </small>

            <h2>
              {plan.name}
            </h2>

            <p>
              {plan.tagline}
            </p>


            <div className="big">

              $
              {Number(plan.price).toFixed(0)}

              <small>
                /month
              </small>

            </div>


            <div className="meta">

              Up to {plan.max_users} users

              <br />

              {plan.max_projects > 1000
                ? 'Unlimited'
                : plan.max_projects}

              {' '}projects

            </div>


            <ul>

              {plan.features.map(
                (feature) => (

                  <li key={feature}>

                    <Check size={13} />

                    {feature}

                  </li>

                )
              )}

            </ul>

          </section>

        ))}

      </div>

    </main>
  );
}


/* =========================================================
   PROFILE
========================================================= */

function Profile({ user }) {

  return (
    <main>

      <Title
        label="Account"
        title="Your profile."
        text="Your PlanWise account details."
      />


      <section className="surface profile">

        <div className="big-avatar">

          {user.name?.[0]?.toUpperCase() ||
            'U'}

        </div>


        <div>

          <h2>
            {user.name}
          </h2>

          <p>
            {user.email}
          </p>

          <span>
            PlanWise member
          </span>

        </div>


        <div className="profile-grid">

          <div>

            <small>
              Name
            </small>

            <b>
              {user.name}
            </b>

          </div>


          <div>

            <small>
              Email
            </small>

            <b>
              {user.email}
            </b>

          </div>


          <div>

            <small>
              Account ID
            </small>

            <b>
              PW-{user.id}
            </b>

          </div>

        </div>

      </section>

    </main>
  );
}


/* =========================================================
   SETTINGS
========================================================= */

function SettingsPage() {

  return (
    <main>

      <Title
        label="Preferences"
        title="Settings."
        text="Personalize your PlanWise experience."
      />


      <section className="surface settings">

        <div>

          <span>

            <b>
              Appearance
            </b>

            <p>
              Switch between light and dark mode.
            </p>

          </span>

          <ThemeToggle />

        </div>


        <div>

          <span>

            <b>
              Chat history
            </b>

            <p>
              Previous conversations can be
              reopened from the sidebar.
            </p>

          </span>

          <MessageCircle size={19} />

        </div>


        <div>

          <span>

            <b>
              Recommendation engine
            </b>

            <p>
              Transparent rule-based scoring is
              used for the core recommendation.
            </p>

          </span>

          <Sparkles size={19} />

        </div>

      </section>

    </main>
  );
}


/* =========================================================
   EXPORT
========================================================= */

export default App;

