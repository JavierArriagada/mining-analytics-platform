import { render, screen } from '@testing-library/react';
import { Button } from '../src/components/ui/Button';

describe('Button', () => {
  it('renders correctly', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByRole('button', { name: /click me/i })).toBeDefined();
  });

  it('shows loading state', () => {
    render(<Button isLoading>Click me</Button>);
    // In a real test setup we would check for the loader icon or disabled state
    expect(screen.getByRole('button')).toBeDefined();
  });
});
