import { Link, Route, Routes } from "react-router-dom";
import { HomePage } from "./pages/HomePage";
import { ThemeSelectionPage } from "./pages/ThemeSelectionPage";
import { StoryPage } from "./pages/StoryPage";
import { StoryListPage } from "./pages/StoryListPage";

export default function App() {
  return (
    <>
      <nav className="nav">
        <Link to="/" className="brand">STORYTELLER</Link>
        <div>
          <Link to="/new">New Story</Link>
          <Link to="/stories">My Stories</Link>
        </div>
      </nav>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/new" element={<ThemeSelectionPage />} />
        <Route path="/story/:id" element={<StoryPage />} />
        <Route path="/stories" element={<StoryListPage />} />
        <Route path="*" element={<HomePage />} />
      </Routes>
    </>
  );
}
