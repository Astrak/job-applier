import { useState, useCallback, useEffect } from 'react';
import { toast } from 'react-hot-toast';

interface UseApiState<T> {
  data: T | null;
  loading: boolean;
  error: string | null;
}

interface UseApiReturn<T> extends UseApiState<T> {
  execute: (...args: any[]) => Promise<T | null>;
  reset: () => void;
  setData: (data: T | null) => void;
}

export function useApi<T>(
  apiFunction: (...args: any[]) => Promise<T>,
  options: {
    immediate?: boolean;
    onSuccess?: (data: T) => void;
    onError?: (error: string) => void;
    showToast?: boolean;
    toastMessage?: string;
    errorToastMessage?: string;
  } = {}
): UseApiReturn<T> {
  const {
    immediate = false,
    onSuccess,
    onError,
    showToast = true,
    toastMessage = 'Operation completed successfully',
    errorToastMessage = 'An error occurred'
  } = options;

  const [state, setState] = useState<UseApiState<T>>({
    data: null,
    loading: false,
    error: null
  });

  const execute = useCallback(
    async (...args: any[]): Promise<T | null> => {
      setState(prev => ({ ...prev, loading: true, error: null }));
      
      try {
        const result = await apiFunction(...args);
        setState(prev => ({ ...prev, data: result, loading: false }));
        
        if (onSuccess) {
          onSuccess(result);
        }
        
        if (showToast && toastMessage) {
          toast.success(toastMessage);
        }
        
        return result;
      } catch (error: any) {
        const errorMessage = error.response?.data?.detail || error.message || errorToastMessage;
        setState(prev => ({ ...prev, error: errorMessage, loading: false }));
        
        if (onError) {
          onError(errorMessage);
        }
        
        if (showToast) {
          toast.error(errorMessage);
        }
        
        return null;
      }
    },
    [apiFunction, onSuccess, onError, showToast, toastMessage, errorToastMessage]
  );

  const reset = useCallback(() => {
    setState({
      data: null,
      loading: false,
      error: null
    });
  }, []);

  const setData = useCallback((data: T | null) => {
    setState(prev => ({ ...prev, data }));
  }, []);

  useEffect(() => {
    if (immediate) {
      execute();
    }
  }, [immediate, execute]);

  return {
    ...state,
    execute,
    reset,
    setData
  };
}

// Specialized hooks for common API patterns
export function useApiWithRefresh<T>(
  apiFunction: (...args: any[]) => Promise<T>,
  dependencies: any[] = [],
  options: {
    immediate?: boolean;
    onSuccess?: (data: T) => void;
    onError?: (error: string) => void;
    showToast?: boolean;
    toastMessage?: string;
    errorToastMessage?: string;
  } = {}
): UseApiReturn<T> & { refresh: () => void } {
  const apiState = useApi(apiFunction, options);
  
  const refresh = useCallback(() => {
    apiState.execute();
  }, [apiState]);

  useEffect(() => {
    if (options.immediate !== false) {
      refresh();
    }
  }, dependencies);

  return {
    ...apiState,
    refresh
  };
}

export function useApiMutation<T>(
  apiFunction: (...args: any[]) => Promise<T>,
  options: {
    onSuccess?: (data: T) => void;
    onError?: (error: string) => void;
    showToast?: boolean;
    toastMessage?: string;
    errorToastMessage?: string;
  } = {}
): UseApiReturn<T> & { mutate: (...args: any[]) => Promise<T | null> } {
  const apiState = useApi(apiFunction, { ...options, immediate: false });
  
  const mutate = useCallback(
    async (...args: any[]): Promise<T | null> => {
      return await apiState.execute(...args);
    },
    [apiState]
  );

  return {
    ...apiState,
    mutate
  };
}

// Hook for managing multiple API calls
export function useMultipleApis<T extends Record<string, any>>(
  apiFunctions: T,
  options: {
    immediate?: boolean;
    onSuccess?: (results: { [K in keyof T]: Awaited<ReturnType<T[K]>> }) => void;
    onError?: (errors: { [K in keyof T]: string | null }) => void;
    showToast?: boolean;
  } = {}
) {
  const [state, setState] = useState<{
    data: { [K in keyof T]: Awaited<ReturnType<T[K]>> | null };
    loading: { [K in keyof T]: boolean };
    error: { [K in keyof T]: string | null };
  }>(() => {
    const initial: any = {};
    Object.keys(apiFunctions).forEach(key => {
      initial[key] = { data: null, loading: false, error: null };
    });
    return initial;
  });

  const executeAll = useCallback(async () => {
    const results: any = {};
    const errors: any = {};
    
    // Set all to loading
    setState(prev => ({
      ...prev,
      loading: Object.keys(apiFunctions).reduce((acc, key) => ({ ...acc, [key]: true }), {})
    }));

    try {
      const promises = Object.entries(apiFunctions).map(async ([key, func]) => {
        try {
          const result = await func();
          results[key] = result;
          return { key, result, error: null };
        } catch (error: any) {
          const errorMessage = error.response?.data?.detail || error.message || 'An error occurred';
          errors[key] = errorMessage;
          return { key, result: null, error: errorMessage };
        }
      });

      const resolved = await Promise.all(promises);
      
      // Update state with results
      setState(prev => ({
        data: resolved.reduce((acc, { key, result }) => ({ ...acc, [key]: result }), prev.data),
        loading: Object.keys(apiFunctions).reduce((acc, key) => ({ ...acc, [key]: false }), {}),
        error: resolved.reduce((acc, { key, error }) => ({ ...acc, [key]: error }), prev.error)
      }));

      if (options.onSuccess) {
        options.onSuccess(results);
      }

      if (options.onError && Object.keys(errors).length > 0) {
        options.onError(errors);
      }

      return results;
    } catch (error) {
      console.error('Error executing multiple APIs:', error);
      return null;
    }
  }, [apiFunctions, options]);

  const executeOne = useCallback(async (key: keyof T) => {
    const func = apiFunctions[key];
    if (!func) return null;

    setState(prev => ({
      ...prev,
      loading: { ...prev.loading, [key]: true },
      error: { ...prev.error, [key]: null }
    }));

    try {
      const result = await func();
      setState(prev => ({
        ...prev,
        data: { ...prev.data, [key]: result },
        loading: { ...prev.loading, [key]: false }
      }));
      return result;
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'An error occurred';
      setState(prev => ({
        ...prev,
        error: { ...prev.error, [key]: errorMessage },
        loading: { ...prev.loading, [key]: false }
      }));
      return null;
    }
  }, [apiFunctions]);

  useEffect(() => {
    if (options.immediate !== false) {
      executeAll();
    }
  }, [executeAll, options.immediate]);

  return {
    state,
    executeAll,
    executeOne,
    reset: () => {
      setState(prev => ({
        data: Object.keys(apiFunctions).reduce((acc, key) => ({ ...acc, [key]: null }), {}),
        loading: Object.keys(apiFunctions).reduce((acc, key) => ({ ...acc, [key]: false }), {}),
        error: Object.keys(apiFunctions).reduce((acc, key) => ({ ...acc, [key]: null }), {})
      }));
    }
  };
}
