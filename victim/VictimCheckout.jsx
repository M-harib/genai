'use client';

import React, { useState, useRef } from 'react';

export default function VictimCheckout() {
  // Form state
  const [firstName, setFirstName] = useState('');
  const [lastName, setLastName] = useState('');
  const [email, setEmail] = useState('');
  const [quantity, setQuantity] = useState('1');
  const [companyLogo, setCompanyLogo] = useState(null);
  const [termsAccepted, setTermsAccepted] = useState(false);
  
  // Error state - when true, show the catastrophic error screen
  const [isCrashed, setIsCrashed] = useState(false);
  const [errorMessage, setErrorMessage] = useState('');
  
  // Track button clicks for the Button Smasher bug
  const clickTimestamps = useRef([]);

  // Bug 2: The Overflow Trap - Monitor First Name length
  const handleFirstNameChange = (e) => {
    const value = e.target.value;
    setFirstName(value);
    
    if (value.length > 500) {
      triggerCrash('Bug 2: OVERFLOW TRAP TRIGGERED - First Name exceeds 500 characters');
    }
  };

  // Bug 4: The File Type Trap - Check file extension
  const handleFileUpload = (e) => {
    const file = e.target.files[0];
    if (file) {
      const fileName = file.name.toLowerCase();
      const extension = fileName.substring(fileName.lastIndexOf('.'));
      
      if (extension === '.txt' || extension === '.pdf') {
        triggerCrash('Bug 4: FILE TYPE TRAP TRIGGERED - Invalid file type detected (.txt or .pdf)');
        e.target.value = ''; // Clear the input
        return;
      }
      
      setCompanyLogo(file);
    }
  };

  // Bug 3: The Button Smasher - Track rapid clicks
  const handleButtonClick = () => {
    const now = Date.now();
    clickTimestamps.current.push(now);
    
    // Keep only clicks from the last 2 seconds
    clickTimestamps.current = clickTimestamps.current.filter(
      timestamp => now - timestamp < 2000
    );
    
    // Check if more than 3 clicks in 2 seconds
    if (clickTimestamps.current.length > 3) {
      triggerCrash('Bug 3: BUTTON SMASHER DETECTED - More than 3 clicks within 2 seconds');
      return;
    }
    
    // Proceed with form submission validation
    handleSubmit();
  };

  // Main form submission with Bug 1 check
  const handleSubmit = () => {
    // Bug 1: The Negative Number Trap
    const quantityValue = parseFloat(quantity);
    if (quantityValue < 0) {
      triggerCrash('Bug 1: NEGATIVE NUMBER TRAP TRIGGERED - Quantity cannot be negative');
      return;
    }

    // Normal validation (but will never succeed if bugs trigger)
    if (!firstName || !lastName || !email || !quantity || !termsAccepted) {
      alert('Please fill in all required fields and accept the terms.');
      return;
    }

    // This would normally process the checkout
    alert('Checkout Successful! (This means no bugs were triggered)');
  };

  // Trigger the catastrophic crash screen
  const triggerCrash = (message) => {
    setErrorMessage(message);
    setIsCrashed(true);
  };

  // Catastrophic Error Screen
  if (isCrashed) {
    return (
      <div className="min-h-screen bg-red-600 flex items-center justify-center p-8">
        <div className="max-w-4xl w-full">
          <div className="bg-red-700 border-4 border-red-900 rounded-lg p-12 shadow-2xl">
            <div className="text-center space-y-6">
              {/* Skull/Error Icon */}
              <div className="flex justify-center">
                <div className="bg-red-900 rounded-full p-8">
                  <svg className="w-24 h-24 text-red-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                  </svg>
                </div>
              </div>
              
              {/* Error Title */}
              <h1 className="text-6xl font-black text-white tracking-wider animate-pulse">
                500
              </h1>
              <h2 className="text-4xl font-bold text-red-100 uppercase tracking-wide">
                Internal Server Error
              </h2>
              
              {/* Error Details */}
              <div className="bg-red-900 border-2 border-red-950 rounded p-6 mt-8">
                <p className="text-red-100 font-mono text-lg font-semibold mb-4">
                  UNHANDLED EXCEPTION
                </p>
                <p className="text-red-200 font-mono text-sm break-all">
                  {errorMessage}
                </p>
              </div>
              
              {/* Stack Trace Simulation */}
              <div className="bg-black/40 rounded p-6 text-left mt-6">
                <p className="text-red-300 font-mono text-xs leading-relaxed">
                  at handleFormSubmission (checkout.js:247:15)<br />
                  at processInput (validation.js:89:22)<br />
                  at validateUserData (middleware.js:156:8)<br />
                  at RuntimeError.execute (core.js:1043:31)<br />
                  at Object.&lt;anonymous&gt; (server.js:2891:17)
                </p>
              </div>

              {/* Fatal Error Message */}
              <div className="mt-8 pt-8 border-t-2 border-red-800">
                <p className="text-red-100 text-2xl font-bold mb-2">
                  ❌ FATAL ERROR ❌
                </p>
                <p className="text-red-200 text-sm">
                  The application has encountered a critical error and cannot continue.
                </p>
                <p className="text-red-300 text-xs mt-4 font-mono">
                  Error ID: {Math.random().toString(36).substr(2, 9).toUpperCase()}
                </p>
              </div>

              {/* Reload Button */}
              <button 
                onClick={() => window.location.reload()}
                className="mt-8 bg-red-900 hover:bg-red-950 text-red-100 font-bold py-4 px-8 rounded-lg border-2 border-red-950 transition-all duration-200 transform hover:scale-105"
              >
                Reload Application
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // Normal Beautiful Checkout UI
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-3xl mx-auto">
        {/* Header */}
        <div className="text-center mb-10">
          <div className="flex justify-center mb-4">
            <div className="bg-indigo-600 rounded-full p-3">
              <svg className="w-10 h-10 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
              </svg>
            </div>
          </div>
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Complete Your Order</h1>
          <p className="text-gray-600 text-lg">Join thousands of teams already using CloudSaaS Pro</p>
        </div>

        {/* Main Card */}
        <div className="bg-white rounded-2xl shadow-xl border border-gray-200 overflow-hidden">
          {/* Pricing Banner */}
          <div className="bg-gradient-to-r from-indigo-600 to-purple-600 px-8 py-6">
            <div className="flex items-center justify-between text-white">
              <div>
                <p className="text-sm font-medium opacity-90">Enterprise Plan</p>
                <p className="text-3xl font-bold">$99<span className="text-lg font-normal">/license/month</span></p>
              </div>
              <div className="text-right">
                <p className="text-sm opacity-90">Billed Annually</p>
                <p className="text-lg font-semibold">Save 20%</p>
              </div>
            </div>
          </div>

          {/* Form */}
          <div className="px-8 py-8">
            <form onSubmit={(e) => e.preventDefault()} className="space-y-6">
              {/* Name Fields */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <label htmlFor="firstName" className="block text-sm font-semibold text-gray-700 mb-2">
                    First Name *
                  </label>
                  <input
                    type="text"
                    id="firstName"
                    value={firstName}
                    onChange={handleFirstNameChange}
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all duration-200 text-gray-900"
                    placeholder="John"
                    required
                  />
                </div>
                <div>
                  <label htmlFor="lastName" className="block text-sm font-semibold text-gray-700 mb-2">
                    Last Name *
                  </label>
                  <input
                    type="text"
                    id="lastName"
                    value={lastName}
                    onChange={(e) => setLastName(e.target.value)}
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all duration-200 text-gray-900"
                    placeholder="Doe"
                    required
                  />
                </div>
              </div>

              {/* Email */}
              <div>
                <label htmlFor="email" className="block text-sm font-semibold text-gray-700 mb-2">
                  Business Email *
                </label>
                <input
                  type="email"
                  id="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all duration-200 text-gray-900"
                  placeholder="john.doe@company.com"
                  required
                />
              </div>

              {/* Number of Licenses */}
              <div>
                <label htmlFor="quantity" className="block text-sm font-semibold text-gray-700 mb-2">
                  Number of Licenses *
                </label>
                <input
                  type="number"
                  id="quantity"
                  value={quantity}
                  onChange={(e) => setQuantity(e.target.value)}
                  className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all duration-200 text-gray-900"
                  placeholder="1"
                  min="1"
                  required
                />
                <p className="mt-2 text-sm text-gray-500">
                  Total: <span className="font-bold text-gray-900">${Math.max(0, quantity * 99)}</span>/month
                </p>
              </div>

              {/* Company Logo Upload */}
              <div>
                <label htmlFor="logo" className="block text-sm font-semibold text-gray-700 mb-2">
                  Upload Company Logo
                </label>
                <div className="mt-1 flex justify-center px-6 pt-5 pb-6 border-2 border-gray-300 border-dashed rounded-lg hover:border-indigo-400 transition-colors duration-200">
                  <div className="space-y-2 text-center">
                    <svg className="mx-auto h-12 w-12 text-gray-400" stroke="currentColor" fill="none" viewBox="0 0 48 48">
                      <path d="M28 8H12a4 4 0 00-4 4v20m32-12v8m0 0v8a4 4 0 01-4 4H12a4 4 0 01-4-4v-4m32-4l-3.172-3.172a4 4 0 00-5.656 0L28 28M8 32l9.172-9.172a4 4 0 015.656 0L28 28m0 0l4 4m4-24h8m-4-4v8m-12 4h.02" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
                    </svg>
                    <div className="flex text-sm text-gray-600">
                      <label htmlFor="logo" className="relative cursor-pointer bg-white rounded-md font-medium text-indigo-600 hover:text-indigo-500 focus-within:outline-none">
                        <span>Upload a file</span>
                        <input 
                          id="logo" 
                          name="logo" 
                          type="file" 
                          className="sr-only" 
                          onChange={handleFileUpload}
                          accept="image/*"
                        />
                      </label>
                      <p className="pl-1">or drag and drop</p>
                    </div>
                    <p className="text-xs text-gray-500">PNG, JPG, GIF up to 10MB</p>
                    {companyLogo && (
                      <p className="text-sm text-green-600 font-medium">✓ {companyLogo.name}</p>
                    )}
                  </div>
                </div>
              </div>

              {/* Terms and Conditions */}
              <div className="flex items-start">
                <div className="flex items-center h-5 mt-1">
                  <input
                    id="terms"
                    type="checkbox"
                    checked={termsAccepted}
                    onChange={(e) => setTermsAccepted(e.target.checked)}
                    className="w-4 h-4 border-gray-300 rounded text-indigo-600 focus:ring-indigo-500 cursor-pointer"
                    required
                  />
                </div>
                <div className="ml-3">
                  <label htmlFor="terms" className="text-sm text-gray-700 cursor-pointer">
                    I agree to the{' '}
                    <a href="#" className="text-indigo-600 hover:text-indigo-500 font-medium">
                      Terms of Service
                    </a>
                    {' '}and{' '}
                    <a href="#" className="text-indigo-600 hover:text-indigo-500 font-medium">
                      Privacy Policy
                    </a>
                  </label>
                </div>
              </div>

              {/* Submit Button */}
              <button
                type="button"
                onClick={handleButtonClick}
                className="w-full bg-gradient-to-r from-indigo-600 to-purple-600 text-white font-bold py-4 px-6 rounded-lg hover:from-indigo-700 hover:to-purple-700 focus:outline-none focus:ring-4 focus:ring-indigo-300 transition-all duration-200 transform hover:scale-[1.02] shadow-lg"
              >
                Complete Checkout
              </button>

              {/* Security Badge */}
              <div className="flex items-center justify-center space-x-2 text-sm text-gray-500 pt-4">
                <svg className="w-5 h-5" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M5 9V7a5 5 0 0110 0v2a2 2 0 012 2v5a2 2 0 01-2 2H5a2 2 0 01-2-2v-5a2 2 0 012-2zm8-2v2H7V7a3 3 0 016 0z" clipRule="evenodd" />
                </svg>
                <span>Secured by 256-bit SSL encryption</span>
              </div>
            </form>
          </div>

          {/* Trust Badges */}
          <div className="bg-gray-50 px-8 py-6 border-t border-gray-200">
            <div className="flex items-center justify-between text-gray-400 text-xs">
              <div className="flex items-center space-x-2">
                <svg className="w-8 h-8" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
                </svg>
                <span className="font-medium text-gray-600">Stripe</span>
              </div>
              <div className="text-right">
                <p className="text-gray-500 font-medium">Trusted by 50,000+ companies worldwide</p>
              </div>
            </div>
          </div>
        </div>

        {/* Footer Note */}
        <p className="text-center text-sm text-gray-500 mt-8">
          Need help? Contact our sales team at{' '}
          <a href="mailto:sales@cloudsaas.com" className="text-indigo-600 hover:text-indigo-500 font-medium">
            sales@cloudsaas.com
          </a>
        </p>
      </div>
    </div>
  );
}
