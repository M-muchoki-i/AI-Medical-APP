import { useForm } from "react-hook-form";

export default function App() {
  const {
    register,
    handleSubmit,

    formState: { errors },
  } = useForm();

  const onSubmit = (data) => console.log(data);

  // console.log(watch("example")); // watch input value by passing the name of it

  return (
    /* "handleSubmit" will validate your inputs before invoking "onSubmit" */
    <form
      onSubmit={handleSubmit(onSubmit)}
      className="max-w-md mx-auto p-6 bg-[#66A3FF] rounded-lg"
    >
      <div className="space-y-2">
        <label
          className="block text-sm font-medium text-gray-300"
          htmlFor="raw-input"
        >
          Description of Symptoms
        </label>
        <textarea
          id="symptomsDescription"
          placeholder="Enter detailed symptoms, e.g., pain location, duration, severity..."
          rows={4}
          className="w-full p-4 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-vertical transition-all duration-200 min-h-[100px]"
          {...register("symptomsDescription", {
            required: "Symptoms description is required",
            minLength: {
              value: 10,
              message: "Must be at least 10 characters",
            },
            maxLength: {
              value: 500,
              message: "Max 500 characters",
            },
          })}
        />
        {errors.symptomsDescription && (
          <p className="mt-1 text-sm text-red-600">
            {errors.symptomsDescription.message}
          </p>
        )}
      </div>
      <div>
        <lable htmlFor="symptoms">Symptoms</lable>
        <textarea
          id="symptoms"
          placeholder="Enter symptoms, e.g., headache, fever, fatigue..."
          rows={2}
          className="w-full p-4 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-vertical transition-all duration-200 min-h-[100px]"
          {...register("symptoms", { required: "Symptoms are required" })}
        />
        {errors.symptoms && (
          <p className="mt-1 text-sm text-red-600">{errors.symptoms.message}</p>
        )}
      </div>
      <div>
        <lable
          className="block text-sm font-medium text-gray-300"
          htmlFor="duration"
        >
          Duration of symptoms
        </lable>
        <input
          id="duration"
          type="text"
          placeholder="e.g :today,yesterday,jana,leo"
          className="w-full p-4 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-vertical transition-all duration-200"
          {...register("duration", { required: "Duration is required" })}
        >
          {errors.duration && (
            <p className="mt-1 text-sm text-red-600">
              {errors.duration.message}
            </p>
          )}
        </input>
      </div>
      <div>
        <lable
          className="block text-sm font-medium text-gray-300"
          htmlFor="severity"
        >
          Severity of symptoms
        </lable>
        <input
          id="severity"
          type="text"
          placeholder="e.g :mild,moderate,severe"
          className="w-full p-4 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-vertical transition-all duration-200"
          {...register("severity", { required: "Severity is required" })}
        >
          {errors.severity && (
            <p className="mt-1 text-sm text-red-600">
              {errors.severity.message}
            </p>
          )}  
        
        </input>
      </div>
      <div>
        <label
          className="block text-sm font-medium text-gray-300"
          htmlFor="possibleCauses"
        >
          Possible Causes
        </label>
        <input 
          id="possibleCauses"
          type="text"
          placeholder="Enter possible causes of symptoms..."
          rows={2}
          className="w-full p-4 bg-gray-800 border border-gray-600 rounded-md text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-vertical transition-all duration-200 min-h-[100px]"
          {...register("possibleCauses", {required: "Possible causes are required",})}
        />
        {errors.possibleCauses && (
          <p className="mt-1 text-sm text-red-600">
            {errors.possibleCauses.message}
          </p>
        )}
      </div>

      <button
        type="submit"
        className="mt-4 px-6 py-2 bg-[#41818B] text-white font-medium rounded-md hover:bg-[#35656f] focus:outline-none focus:ring-2 focus:ring-[#41818B] transition-colors duration-200"
      >
        Submit
      </button>
    </form>
  );
}
